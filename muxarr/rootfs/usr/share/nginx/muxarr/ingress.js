// Keeps Muxarr inside ingress. nginx adds it to every page, after Blazor's own
// script and only on the ingress port, and has already set the page's base to
// the path ingress serves Muxarr under. See /etc/nginx/nginx.conf.
//
// Muxarr writes its links and forms from the root of the host, as
// href="/library", and moves between pages the same way. Most of its pages are
// drawn over a WebSocket, where nginx cannot rewrite them, so the path is put
// back here instead, in the page itself.
;(function () {
  'use strict'

  // The path ingress serves Muxarr under, as nginx wrote it into the base.
  var base = new URL(document.baseURI).pathname.replace(/\/+$/, '')
  if (!base) {
    return
  }

  function isInside(path) {
    return path === base || path.indexOf(base + '/') === 0
  }

  // An address from the root of the host, "/library", becomes one under the
  // ingress path. A relative address, a whole one, or one already under the
  // path is left as it is.
  function fixPath(value) {
    if (
      typeof value !== 'string' ||
      value.charAt(0) !== '/' ||
      value.charAt(1) === '/' ||
      isInside(value.replace(/[?#].*$/, ''))
    ) {
      return value
    }
    return base + value
  }

  // The same for a whole address on this host, which is what Blazor works out
  // from "/library" against the base before moving the page there.
  function fixUrl(value) {
    var url
    try {
      url = new URL(value, document.baseURI)
    } catch (error) {
      return value
    }
    if (url.origin !== location.origin || isInside(url.pathname)) {
      return value
    }
    return url.origin + base + url.pathname + url.search + url.hash
  }

  var attributes = { A: 'href', AREA: 'href', FORM: 'action' }

  function fixElement(element) {
    var name = attributes[element.tagName]
    if (!name) {
      return
    }
    var value = element.getAttribute(name)
    var fixed = fixPath(value)
    if (fixed !== value) {
      element.setAttribute(name, fixed)
    }
  }

  function fixTree(root) {
    if (root.nodeType !== Node.ELEMENT_NODE) {
      return
    }
    fixElement(root)
    var elements = root.querySelectorAll('a[href], area[href], form[action]')
    for (var i = 0; i < elements.length; i++) {
      fixElement(elements[i])
    }
  }

  // Blazor sets an attribute only when the value it renders changes, so one
  // fixed here stays fixed, and one it renders anew is fixed as it arrives,
  // before anyone can click it.
  new MutationObserver(function (mutations) {
    for (var i = 0; i < mutations.length; i++) {
      var mutation = mutations[i]
      if (mutation.type === 'attributes') {
        fixElement(mutation.target)
      } else {
        for (var j = 0; j < mutation.addedNodes.length; j++) {
          fixTree(mutation.addedNodes[j])
        }
      }
    }
  }).observe(document.documentElement, {
    attributeFilter: ['href', 'action'],
    attributes: true,
    childList: true,
    subtree: true,
  })
  fixTree(document.documentElement)

  // Muxarr moves between pages from the server too, as NavigateTo("/library"),
  // and Blazor carries that out by calling this function in the page with the
  // whole address. An address outside the base would load it as a new page,
  // Home Assistant's rather than Muxarr's. Blazor looks the function up when
  // it first calls it, which is after this script has run.
  var navigationManager =
    window.Blazor &&
    window.Blazor._internal &&
    window.Blazor._internal.navigationManager
  if (navigationManager && typeof navigationManager.navigateTo === 'function') {
    var navigateTo = navigationManager.navigateTo
    navigationManager.navigateTo = function (uri, options) {
      return navigateTo.call(this, fixUrl(uri), options)
    }
  } else {
    console.warn(
      'Muxarr ingress: Blazor has no navigateTo to wrap, so pages Muxarr moves to leave ingress.',
    )
  }
})()
