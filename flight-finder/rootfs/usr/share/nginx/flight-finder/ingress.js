// Keeps Flight Finder inside Home Assistant's ingress.
//
// Ingress serves Flight Finder under /api/hassio_ingress/<token>, and Flight
// Finder, a Next.js application built to be served at the root of a host,
// writes every address it uses from that root: the scripts and styles Next.js
// loads, its links and forms, its calls to its own API, the pages its router
// moves to and the pages it sends the browser to by setting window.location.
// Followed as they are, each of those leaves ingress for Home Assistant's own.
// nginx, in /etc/nginx/nginx.conf, adds this script ahead of everything else on
// each page, and rewrites what the page carries when it arrives. This script
// puts the ingress path in front of every root address Flight Finder makes
// once the page is running.
//
// It does nothing on the published port, where the page is served at the root
// and nothing needs moving.
;(() => {
  'use strict'

  const script = document.currentScript
  if (!script) return
  const base = new URL(script.src).pathname.replace(
    /\/_ingress\/flight-finder\.js$/,
    '',
  )
  if (!/^\/api\/hassio_ingress\/[A-Za-z0-9_-]+$/.test(base)) return

  const inside = (path) => path === base || path.startsWith(`${base}/`)

  // A root-relative address, or an absolute one on this origin, that is not
  // inside ingress yet. Anything else, relative, external or already moved, is
  // left as it is.
  const move = (value) => {
    if (typeof value !== 'string') {
      if (value instanceof URL) value = value.href
      else return value
    }
    if (value.startsWith('/') && !value.startsWith('//')) {
      return inside(value.replace(/[?#].*$/, '')) ? value : `${base}${value}`
    }
    if (!/^https?:\/\//i.test(value)) return value
    let url
    try {
      url = new URL(value)
    } catch {
      return value
    }
    if (url.origin !== location.origin || inside(url.pathname)) return value
    return `${url.origin}${base}${url.pathname}${url.search}${url.hash}`
  }

  const moveSrcset = (value) =>
    typeof value === 'string'
      ? value
          .split(',')
          .map((candidate) =>
            candidate.replace(
              /^(\s*)(\S+)/,
              (_, space, url) => space + move(url),
            ),
          )
          .join(',')
      : value

  // Turbopack, which Next.js 16 builds with, loads its chunks from this path
  // when it is set, and from /_next/ otherwise.
  self.TURBOPACK_CHUNK_BASE_PATH = `${base}/_next/`

  // Flight Finder's calls to its own API, and Next.js's to its routes.
  const fetch = window.fetch
  window.fetch = function (input, init) {
    if (input instanceof Request) {
      const moved = move(input.url)
      if (moved !== input.url) input = new Request(moved, input)
    } else {
      input = move(input)
    }
    return fetch.call(this, input, init)
  }

  const open = XMLHttpRequest.prototype.open
  XMLHttpRequest.prototype.open = function (method, url, ...rest) {
    return open.call(this, method, move(url), ...rest)
  }

  if (navigator.sendBeacon) {
    const sendBeacon = navigator.sendBeacon
    navigator.sendBeacon = function (url, data) {
      return sendBeacon.call(this, move(url), data)
    }
  }

  // The hotel map runs MapLibre, which starts a worker from an address it is
  // given from the root.
  for (const name of ['Worker', 'SharedWorker']) {
    const Original = window[name]
    if (typeof Original !== 'function') continue
    window[name] = class extends Original {
      constructor(url, options) {
        super(move(url), options)
      }
    }
  }

  const windowOpen = window.open
  window.open = function (url, ...rest) {
    return windowOpen.call(this, move(url), ...rest)
  }

  // The addresses the router writes into the address bar. Next.js reads them
  // back when the browser goes back or forward, and fetches them again.
  const replaceState = history.replaceState
  for (const name of ['pushState', 'replaceState']) {
    const original = history[name]
    history[name] = function (state, unused, url) {
      return original.call(
        this,
        state,
        unused,
        url === undefined || url === null ? url : move(url),
      )
    }
  }

  // Next.js starts from the address in the address bar, and the server drew
  // the page for the address without the ingress path. Started from the one
  // with it, its pages would see another path than the server did, and React
  // would throw away the page the server sent and draw it again. So the
  // address bar holds the address the server saw until Next.js has started,
  // and the first address Next.js writes there itself, as it does as soon as
  // the page is up, goes back under ingress through the wrappers above. A
  // page that never gets that far is put back under ingress once it has
  // loaded, so that reloading it stays inside.
  if (inside(location.pathname)) {
    const outside = location.pathname.slice(base.length) || '/'
    replaceState.call(
      history,
      history.state,
      '',
      `${outside}${location.search}${location.hash}`,
    )
    addEventListener('load', () => {
      setTimeout(() => {
        if (!inside(location.pathname)) {
          replaceState.call(
            history,
            history.state,
            '',
            move(`${location.pathname}${location.search}${location.hash}`),
          )
        }
      }, 0)
    })
  }

  // Going back or forward, Next.js takes the page's path from the address bar,
  // which by then is under ingress, and its pages would see the ingress path
  // as part of theirs: the menu would light up no item, for one. So the
  // address the server saw is put back in the address bar before Next.js
  // reads it, and the address Next.js writes there once it has drawn the
  // page goes back under ingress, as on loading. This listener is added
  // before any of Next.js's, so it runs first. Writing the address raises a
  // navigation of its own, which the handler further down must not take for
  // one of Flight Finder's.
  let restoring = false
  addEventListener('popstate', () => {
    if (!inside(location.pathname)) return
    const outside = location.pathname.slice(base.length) || '/'
    restoring = true
    try {
      replaceState.call(
        history,
        history.state,
        '',
        `${outside}${location.search}${location.hash}`,
      )
    } finally {
      restoring = false
    }
    setTimeout(() => {
      if (!inside(location.pathname)) {
        replaceState.call(
          history,
          history.state,
          '',
          move(`${location.pathname}${location.search}${location.hash}`),
        )
      }
    }, 0)
  })

  // The addresses React writes into the page: links, forms, images, and the
  // scripts and styles Next.js adds as it loads a page's chunks. Moving them
  // as they are set, rather than after, means the browser never requests the
  // address outside ingress.
  const attributes = new Set(['action', 'formaction', 'href', 'poster', 'src'])
  const setAttribute = Element.prototype.setAttribute
  Element.prototype.setAttribute = function (name, value) {
    const lower = String(name).toLowerCase()
    if (attributes.has(lower)) value = move(String(value))
    else if (lower === 'srcset') value = moveSrcset(String(value))
    return setAttribute.call(this, name, value)
  }

  const properties = [
    [HTMLAnchorElement, 'href', move],
    [HTMLAreaElement, 'href', move],
    [HTMLLinkElement, 'href', move],
    [HTMLScriptElement, 'src', move],
    [HTMLImageElement, 'src', move],
    [HTMLImageElement, 'srcset', moveSrcset],
    [HTMLSourceElement, 'src', move],
    [HTMLSourceElement, 'srcset', moveSrcset],
    [HTMLIFrameElement, 'src', move],
    [HTMLMediaElement, 'src', move],
    [HTMLFormElement, 'action', move],
    [HTMLButtonElement, 'formAction', move],
    [HTMLInputElement, 'formAction', move],
  ]
  for (const [type, name, fix] of properties) {
    const descriptor = Object.getOwnPropertyDescriptor(type.prototype, name)
    if (!descriptor || !descriptor.set) continue
    Object.defineProperty(type.prototype, name, {
      ...descriptor,
      set(value) {
        descriptor.set.call(this, fix(value))
      },
    })
  }

  // The pages Flight Finder sends the browser to itself, as in
  // window.location.href = '/setup' after signing in. Nothing can wrap
  // window.location, so the navigation is caught as it starts, through the
  // Navigation API, and started again at the moved address. A browser without
  // the Navigation API leaves ingress at those points, and DOCS.md says so.
  if (window.navigation) {
    navigation.addEventListener('navigate', (event) => {
      if (
        restoring ||
        !event.cancelable ||
        event.formData ||
        event.downloadRequest !== null
      )
        return
      const destination = event.destination.url
      const moved = move(destination)
      if (moved === destination) return
      event.preventDefault()
      if (event.navigationType === 'replace') location.replace(moved)
      else location.assign(moved)
    })
  } else {
    console.warn(
      'Flight Finder: this browser has no Navigation API, so some of its redirects leave ingress.',
    )
  }

  // Flight Finder registers a service worker at /sw.js, which caches what it
  // fetches by addresses from the root. Under ingress those addresses are Home
  // Assistant's, so none is registered. Flight Finder's pages work without
  // it, and only installing Flight Finder as an app needs it, which ingress
  // cannot offer anyway.
  if (navigator.serviceWorker) {
    navigator.serviceWorker.register = () =>
      Promise.reject(
        new Error('Flight Finder registers no service worker under ingress'),
      )
  }
})()
