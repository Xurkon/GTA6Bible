# Identifier browser

I use this browser to review collectible and activity identifiers alongside their recorded names. I can filter each page without loading the entire catalog. I can select a hexadecimal key to copy it to the clipboard.

<div id="identifier-browser" class="identifier-browser">
  <p><a href="https://github.com/Xurkon/JaviMap/blob/research/progress-identifier-reference/docs-reference/progress-identifier-reference.md">Open the reference and licensing notes on GitHub</a></p>
  <button id="ib-load" type="button">Load identifier catalog</button>
  <div id="ib-controls" hidden>
    <label>Category <select id="ib-category"></select></label>
    <label>Page <select id="ib-page"></select></label>
    <label>Filter this page <input id="ib-filter" type="search" placeholder="Name, finish, number or hash"></label>
  </div>
  <p id="ib-status" role="status" aria-live="polite">The catalog loads on request.</p>
  <div id="ib-frame" class="ib-frame" tabindex="0" aria-label="Scrollable identifier records" hidden>
    <table>
      <thead><tr><th>Item / region</th><th>Marker or source ID</th><th>Provider</th><th>Identifiers and metadata</th><th>Evidence</th></tr></thead>
      <tbody id="ib-rows"></tbody>
    </table>
  </div>
</div>
<link rel="stylesheet" href="../../assets/identifier-browser.css">
<script defer src="../../assets/identifier-browser.js"></script>

## Reading the records

I treat these associations as candidates until a controlled transition, negative controls and a save reload establish the mapping. Card catalog positions are assigned by JaviMap’s load order. They may differ from the game’s displayed numbers. The reference retains source names and shared identifiers where available.
