/**
 * Gate the build on the generated pages: the vendored snapshot of the backpack's ecosystem map must be well formed,
 * and the built home page, overview, reading note, glossary, specifications, matrix, crosswalk and product pages must
 * carry every product, cell, term, specification and source it holds, every page labelled a draft while any product
 * card is a proposal, and every page's footer naming the parent site.
 *
 * It reads the committed snapshot and the built dist/ from disk rather than importing the build, so it cannot share a
 * defect with what it checks. It also follows every internal link in dist/ to its page and fragment, so a page the
 * site no longer has, such as one cut from the glossary, cannot stay linked. Run from apps/site, after Eleventy. Drift from the pinned backpack commit is checked
 * separately, by `check:ecosystem-map`, because that needs the backpack.
 */

import { existsSync, readdirSync, readFileSync } from 'node:fs'
import { dirname, join, resolve } from 'node:path'
import JSON5 from 'json5'
import { type EcosystemMap, expectedPages, mapFaults } from './lib/ecosystem-map.ts'

const DATA = 'src/_data/ecosystemMap.json5'
const PARENT = 'https://knowledgeislands.info'
const FOOTER = /<footer[\s\S]*href="https:\/\/knowledgeislands\.info"[^>]*>a Knowledge Islands microsite/u

const data: unknown = JSON5.parse(readFileSync(DATA, 'utf8'))
const faults = mapFaults(data).map((fault) => `${DATA}: ${fault}`)
let anchors = 0

if (faults.length === 0) {
  const map = data as EcosystemMap
  const drafts = map.products.some((product) => product.status === 'proposal')
  for (const { page, anchors: ids } of expectedPages(map)) {
    const path = `dist/${page}`
    if (!existsSync(path)) {
      faults.push(`${path} is missing; run the Eleventy build first`)
      continue
    }
    const html = readFileSync(path, 'utf8')
    for (const id of ids) if (!html.includes(`id="${id}"`)) faults.push(`${path} does not render #${id}`)
    anchors += ids.length
    if (drafts && !html.includes('Draft, as of'))
      faults.push(`${path} must say the cards are a draft, as of their review date`)
    if (!FOOTER.test(html))
      faults.push(`${path}: the footer must read "a Knowledge Islands microsite" and link to ${PARENT}`)
  }
}

/** Every internal link of every built page must reach a built page, and its fragment an element id in it. */
const checkLinks = (): number => {
  let checked = 0
  const pages = (readdirSync('dist', { recursive: true }) as string[]).filter(
    (path) => path.endsWith('.html') && !path.startsWith('assets/')
  )
  for (const page of pages) {
    const html = readFileSync(join('dist', page), 'utf8')
    for (const [, href] of html.matchAll(/\shref="([^"]+)"/gu)) {
      if (/^(?:[a-z][a-z0-9+.-]*:|\/\/)/iu.test(href)) continue
      const [path, fragment] = href.split('#')
      const target = path === '' ? join('dist', page) : resolve(dirname(join('dist', page)), path)
      checked += 1
      if (!existsSync(target)) {
        faults.push(`dist/${page} links ${href}, which is not built`)
        continue
      }
      if (fragment && target.endsWith('.html') && !readFileSync(target, 'utf8').includes(`id="${fragment}"`))
        faults.push(`dist/${page} links ${href}, but the page has no #${fragment}`)
    }
  }
  return checked
}
const links = faults.length === 0 ? checkLinks() : 0

if (faults.length > 0) {
  for (const fault of faults) console.error(`verify:ecosystem-map: ${fault}`)
  process.exit(1)
}
console.log(`verify:ecosystem-map: ${anchors} generated entries rendered, ${links} internal links followed`)
