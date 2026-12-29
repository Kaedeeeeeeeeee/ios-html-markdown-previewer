LANG, PATH, LABEL, OG_LOCALE, STORE = "en", "en", "English", "en_US", "us"
APP = "HTML Previewer"
PRICE = ("5.99", "USD")
OG_ALT = "HTML Previewer icon with the words “Read the HTML file, not the code.”"
NOT_FOUND = "Page not found."
NAV = dict(skip="Skip to content", menu="Menu", lang="Language", files="File types", open="How to open",
           support="Support", privacy="Privacy Policy", contact="Contact")
META = {
    "home": ("HTML Previewer | Open HTML, Markdown and ZIP files on iPhone",
             "Open HTML, Markdown, ZIP, JSON and CSV files you receive by email or chat on iPhone and iPad. One-time purchase, no ads, no account. Requires iOS 17 or later."),
    "support": ("HTML Previewer Support | Files that won’t open, garbled text, missing images",
                "Help for HTML Previewer on iPhone and iPad: files that won’t open, garbled text, missing images or styles, ZIP limits, PDF export, and how to contact us."),
    "privacy": ("HTML Previewer Privacy Policy",
                "Where HTML Previewer stores your files, what network requests an HTML file can make, and how to delete your data. The app collects no data and never uploads your files."),
}
LEAD = "HTML Previewer is an iPhone and iPad app that shows the HTML files you receive as pages, the way a browser would. It also reads Markdown, ZIP, JSON, CSV and more."
FACTS = "$5.99 one-time purchase · iOS 17 / iPadOS 17 or later · No ads, no account"

FAQ = [
    ("Which devices does it support?", "iPhone with iOS 17 or later and iPad with iPadOS 17 or later. The app is available in English, Japanese, and Simplified and Traditional Chinese."),
    ("Is there a subscription or in-app purchase?", "No. You pay once on the App Store ($5.99 in the US) and get every feature."),
    ("Do I need an account?", "No. The app has no accounts and no ads."),
    ("Where are my files stored?", "The app makes its own copy and keeps it on your iPhone or iPad. Your original file is not changed, and the app never sends it to the developer."),
    ("How is this different from the built-in iPhone preview?", "For a quick look at a simple HTML file, the built-in preview may be enough. HTML Previewer is for opening ZIP reports with their images and styles, searching within a document, jumping between headings, picking up where you left off, and exporting to PDF."),
    ("Can I edit files?", "No, it is a reader. You can share the original file, and export HTML and Markdown as PDF."),
    ("Can I open a web address?", "No. Open web addresses in Safari or another browser. This app opens files, and text such as HTML that you paste in."),
    ("Does it work offline?", "Yes. Files you have imported can be read without a connection, including Markdown math and Mermaid diagrams. If an HTML file uses images or scripts from the internet, those parts still need a connection."),
]


def home(faq):
    return f"""<main id="main">
<section class="hero"><div class="wrap">
<div class="hero-copy">
<h1>Read the HTML file, not the code.</h1>
<p class="lead">{LEAD}</p>
<a class="get" href="%STORE%">View on the App Store</a>
<p class="facts">{FACTS}</p>
</div>
<div class="stage">
<pre class="raw sheet" aria-hidden="true">weekly-report.html

&lt;<b>h1</b>&gt;Weekly project report&lt;/<b>h1</b>&gt;
&lt;<b>section</b> class=<i>"stats"</i>&gt;
  &lt;<b>p</b>&gt;12 Completed&lt;/<b>p</b>&gt;
  &lt;<b>p</b>&gt;3 In review&lt;/<b>p</b>&gt;
  &lt;<b>p</b>&gt;5 Next week&lt;/<b>p</b>&gt;
&lt;/<b>section</b>&gt;</pre>
<div class="view"><img src="%UP%assets/en-html.webp" width="640" height="1392" alt="A weekly HTML report open in the app, shown as a page with totals and a bar chart"></div>
</div>
</div></section>

<section class="band" id="files"><div class="wrap">
<h2>Files it can open</h2>
<p class="intro">Not only HTML. It reads the other formats that tend to arrive with it, too.</p>
<div class="tablewrap"><table class="stack">
<thead><tr><th>Format and extension</th><th>How it is shown</th><th>Good to know</th></tr></thead>
<tbody>
<tr><th scope="row">HTML<span class="ext">.html .htm</span></th><td>As a page, with its layout, graphics and animation</td><td>You choose whether JavaScript runs</td></tr>
<tr><th scope="row">ZIP<span class="ext">.zip</span></th><td>The HTML or Markdown inside, with its bundled CSS and images. You can switch between pages</td><td>Up to 100 MB; 300 MB and 5,000 files once expanded. No password-protected archives</td></tr>
<tr><th scope="row">Markdown<span class="ext">.md .markdown</span></th><td>Headings, tables, highlighted code, math and Mermaid diagrams</td><td>Images hosted on the internet are not loaded</td></tr>
<tr><th scope="row">JSON<span class="ext">.json</span></th><td>A tree you can expand, plus source with line numbers</td><td>Structure view up to 2 MB. JSONC comments are not supported</td></tr>
<tr><th scope="row">YAML<span class="ext">.yaml .yml</span></th><td>The same tree and source views, with multiple documents</td><td>Structure view up to 2 MB</td></tr>
<tr><th scope="row">CSV, TSV<span class="ext">.csv .tsv</span></th><td>As a table, with number columns aligned right</td><td>The table shows the first 500 rows. Read the rest in Raw Text</td></tr>
<tr><th scope="row">Mermaid<span class="ext">.mmd .mermaid</span></th><td>Drawn as flowcharts, sequence diagrams and more</td><td>Works offline</td></tr>
<tr><th scope="row">SVG<span class="ext">.svg</span></th><td>As an image</td><td>Scripts and external resources inside the SVG are not loaded</td></tr>
</tbody></table></div>
<p class="note">Word, Excel and PDF files are not supported.</p>
</div></section>

<section class="band tint" id="open"><div class="wrap">
<h2>Open a file from wherever it arrived</h2>
<p class="intro">If HTML Previewer does not appear in the share menu, save the file to the Files app first, then pick it from inside the app.</p>
<div class="ways">
<div class="sheet"><h3>From Files</h3><ol><li>In HTML Previewer, tap <span class="menu">Open File</span>, or <span class="menu">Open ZIP Package</span> for a ZIP.</li><li>Choose your file. You can select several at once.</li></ol></div>
<div class="sheet"><h3>From an email attachment</h3><ol><li>Open or touch and hold the attachment, then open the share menu.</li><li>Choose HTML Previewer. If it is not listed, choose <span class="menu">Save to Files</span> and open it from the app.</li></ol></div>
<div class="sheet"><h3>From LINE or another chat app</h3><ol><li>Open the file in the chat, then open the share menu.</li><li>Choose HTML Previewer or <span class="menu">Save to Files</span>.</li></ol><p>Some chat apps keep files only for a limited time, so save the ones you need.</p></div>
<div class="sheet"><h3>From copied HTML or text</h3><ol><li>Tap <span class="menu">Paste to Preview</span>.</li><li>Paste HTML, Markdown, JSON or YAML, then tap <span class="menu">Preview</span>.</li></ol><p>Handy for checking HTML that an AI chat has just written for you.</p></div>
</div>
<p class="note">AirDrop and other apps work too. Menu names and order depend on your version of iOS and the app you are opening from.</p>
</div></section>

<section class="band"><div class="wrap">
<h2>When a file doesn’t look right</h2>
<div class="fix" style="margin-top:36px">
<div><div><h3>The text is garbled</h3><p class="sample">donâ€™t → <b>don’t</b></p></div><div><p>The file was saved in one text encoding and read in another. This is more likely when the HTML has no <code>&lt;meta charset="UTF-8"&gt;</code> line.</p><p>The reliable fix is to save the file again as UTF-8 and, for HTML, include that line. HTML in an older encoding is fine as long as it declares that encoding correctly.</p><p>Markdown, CSV and YAML can be UTF-8 or UTF-16; JSON must be UTF-8. Convert text and CSV files in older encodings such as Windows-1252 or Shift_JIS before opening them.</p></div></div>
<div><div><h3>Images or styles are missing</h3><pre class="tree" aria-label="Example folder to compress as a ZIP">report.zip
├ index.html
├ css/style.css
└ images/chart.png</pre></div><div><p>If the HTML refers to separate CSS or image files with a relative path such as <code>images/chart.png</code>, opening the HTML on its own leaves them behind.</p><p>Keep the folder layout, compress the HTML, CSS and images into one ZIP, and open that. An <code>index.html</code> at the top level is used as the first page.</p></div></div>
<div><div><h3>Buttons or charts don’t respond</h3></div><div><p>Safe Preview turns off the page’s JavaScript. If you trust the file, choose Interactive from the mode button at the bottom of the screen.</p><p>Links to other websites and form submissions are blocked in both modes.</p></div></div>
</div>
<p class="note"><a href="%UP%en/support/">More fixes on the support page</a></p>
</div></section>

<section class="band tint" id="privacy"><div class="wrap">
<h2>Do my files leave my device?</h2>
<p class="intro">The app never uploads them. Files are processed and stored on your iPhone or iPad. An HTML file can, however, make network requests of its own.</p>
<div class="tablewrap"><table class="stack">
<thead><tr><th>HTML preview mode</th><th>Page JavaScript</th><th>Images and other internet resources</th></tr></thead>
<tbody>
<tr><th scope="row">Interactive<br>(default)</th><td data-l="Page JavaScript">Runs</td><td data-l="Images and other internet resources">Loaded. Page scripts may also connect</td></tr>
<tr><th scope="row">Safe Preview</th><td data-l="Page JavaScript">Off</td><td data-l="Images and other internet resources">Blocked</td></tr>
</tbody></table></div>
<p class="note">For HTML from someone you don’t know, go offline before opening it, then switch to Safe Preview. The mode is remembered for each file. <a href="%UP%en/privacy/">Privacy Policy</a></p>
</div></section>

<section class="band"><div class="wrap">
<h2>Easier reading for long documents and data</h2>
<div class="shots" style="margin-top:36px">
<figure><div class="crop"><img loading="lazy" src="%UP%assets/en-markdown.webp" width="640" height="1392" alt="Developer notes in Markdown with highlighted Swift code and an equation"></div><figcaption><b>Markdown</b>Copy code with one tap. Adjust text size and line spacing.</figcaption></figure>
<figure><div class="crop"><img loading="lazy" src="%UP%assets/en-json.webp" width="640" height="1392" alt="JSON structure view with keys and values in a tree"></div><figcaption><b>JSON and YAML</b>Search keys and values. Long numeric IDs are never rounded.</figcaption></figure>
<figure><div class="crop"><img loading="lazy" src="%UP%assets/en-csv.webp" width="640" height="1391" alt="CSV table with number columns aligned right"></div><figcaption><b>CSV and TSV</b>The delimiter is detected for you. Scroll sideways for more columns.</figcaption></figure>
<figure><div class="crop"><img loading="lazy" src="%UP%assets/en-mermaid.webp" width="640" height="1391" alt="Flowchart drawn from a Mermaid file"></div><figcaption><b>Mermaid</b>Diagrams written as text, drawn without a connection.</figcaption></figure>
</div>
<div class="wide">
<div class="crop"><img loading="lazy" src="%UP%assets/en-ipad.webp" width="1200" height="1601" alt="A CSV table open on iPad, with task, model and accuracy columns across the wide screen"></div>
<div><h3>Your place, and your files, kept</h3>
<ul class="plain">
<li>Search within HTML and Markdown, and jump by heading</li>
<li>Reopen a document where you stopped reading</li>
<li>Pin files you use often, rename them, and search by filename</li>
<li>Export HTML and Markdown as PDF, or share the original file or ZIP</li>
<li>See the file list and document side by side on iPad</li>
</ul></div>
</div>
</div></section>

<section class="band tint"><div class="wrap price">
<div><h2>Pay once</h2><p class="big" style="margin-top:18px">$5.99</p></div>
<div><ul class="plain"><li>One purchase includes every feature</li><li>No subscription, in-app purchases or ads</li><li>There is no free trial, so please check the formats and limits above before you buy</li></ul><p class="note">US App Store price as of December 29, 2026. Prices vary by region.</p></div>
</div></section>

<section class="band"><div class="wrap">
<h2>Questions and answers</h2>
{faq(FAQ)}
</div></section>

<section class="end"><div class="wrap">
<h2>Got an HTML file? Read it here.</h2>
<p class="lead">Open it on your iPhone without waiting to get back to a computer. If something goes wrong, see <a href="%UP%en/support/">Support</a> or <a href="mailto:%EMAIL%">send us an email</a>.</p>
<a class="get" href="%STORE%">View on the App Store</a>
<p class="facts">{FACTS}</p>
</div></section>
</main>"""


SUPPORT = [
    ("My file won’t open", "<p>Check the extension first. The app opens .html, .htm, .md, .markdown, .json, .yaml, .yml, .csv, .tsv, .mmd, .mermaid, .svg and .zip.</p><p>If you can’t open it from a share menu, choose Save to Files, then select it with Open File in the app. For a ZIP, use Open ZIP Package.</p>"),
    ("The text is garbled", "<p>The cause is the file’s text encoding. The reliable fix is to have it saved again as UTF-8.</p><ul><li>HTML: also include <code>&lt;meta charset=\"UTF-8\"&gt;</code> inside &lt;head&gt;. HTML in another encoding also works if it declares that encoding correctly.</li><li>Markdown, CSV, YAML, Mermaid: save as UTF-8 or UTF-16.</li><li>JSON: save as UTF-8.</li></ul><p>The same steps fix the message “Cannot decode … as text.”</p>"),
    ("Images or styles are missing", "<p>Importing a single HTML file does not bring along the CSS and images from its folder. Keep the folder layout, compress everything into one ZIP, and open the ZIP.</p><p>Use relative paths such as <code>images/chart.png</code>. A path to a place on a computer, such as <code>C:\\report\\chart.png</code>, will not work.</p><p>If images from the internet are missing, check your connection and the preview mode. Safe Preview does not load them. Markdown documents never load images from the internet.</p>"),
    ("A ZIP won’t open", "<p>Check that:</p><ul><li>it contains an HTML or Markdown file</li><li>the ZIP is 100 MB or less, and 300 MB or less once expanded</li><li>it holds no more than 5,000 files, each 100 MB or less</li><li>it has no password</li></ul><p>The first page is index.html at the top level. Without one, the app looks for another HTML file, then Markdown.</p>"),
    ("Buttons or charts don’t respond", "<p>Choose Interactive from the mode button at the bottom of the screen. We recommend it only for files you trust.</p><p>Links to other websites and form submissions do not work in either mode. Pages that depend on a server may not work properly.</p>"),
    ("Nothing opens when I tap a link", "<p>Links to other websites are blocked for safety. In Markdown, tapping a link lets you copy its address to paste into Safari. Links between pages inside a ZIP work normally.</p>"),
    ("Only part of my CSV is shown", "<p>The table shows the first 500 rows. Choose Raw Text from the mode button to read the rest.</p>"),
    ("The JSON structure isn’t shown", "<p>If there is a syntax error, the app points to its line and column. JSONC, with comments or trailing commas, is not supported. For files over 2 MB, only part of the source is shown.</p>"),
    ("How do I export a PDF?", "<p>Open an HTML or Markdown document, tap the share button and choose Export PDF. Wait until the page has finished loading. Export is not available in Raw Text, and moving parts become still in the PDF.</p>"),
    ("How do I delete imported files?", "<p>Swipe left on a file in the list. To remove everything, go to Settings and choose Clear Imported Files. This deletes the app’s copies only; your originals in Files or elsewhere remain.</p>"),
]


def support(faq):
    return f"""<h1>Support</h1>
<p>What to do when a file doesn’t open or display correctly in HTML Previewer for iPhone and iPad, and how to reach us.</p>
<h2>Common problems</h2>
{faq(SUPPORT)}
<h2>Contact</h2>
<p>If that doesn’t help, email <a href="mailto:%EMAIL%">%EMAIL%</a>. These details help us find the cause:</p>
<ul><li>App version, and iOS or iPadOS version</li><li>Device model</li><li>File extension, and the app you opened it from</li><li>The preview mode you were using and any message shown</li></ul>
<p>Please don’t send files that contain personal or confidential information.</p>
<p><a href="https://gist.github.com/Kaedeeeeeeeeee/394a005738e00a0f72bf9bd3a5abd59c">Previous support page (GitHub)</a></p>"""


def privacy():
    return """<h1>Privacy Policy</h1>
<p class="date">Last updated: December 29, 2026 (for app version 1.9.0)</p>
<p>HTML Previewer displays the files you receive on your own device. The developer collects no data through the app.</p>
<h2>What we don’t collect</h2>
<p>There are no accounts, ads, analytics or tracking. The contents of your files, their names and how you use the app are never sent to the developer.</p>
<h2>What is stored on your device</h2>
<ul><li>Copies of files you open, and the expanded contents of ZIP packages</li><li>Documents you create by pasting text</li><li>Each file’s display name, pin, opened date, preview mode and reading position</li><li>Display settings such as text size</li><li>How often and on which days you read, used only to decide when to ask for an App Store rating</li></ul>
<p>All of this is kept in the app’s own storage. If you back up your device with iCloud or another method, it may be included in that backup. You can manage backups in iOS.</p>
<h2>Network requests made by HTML files</h2>
<p>Newly imported HTML opens in Interactive mode. In this mode the page’s JavaScript runs, and images, scripts and other resources are loaded from the internet. The servers they come from receive information such as your IP address. A page’s scripts could also send the page’s contents, or anything you type into it, elsewhere. This is the behavior of the HTML file itself, and the developer receives none of this data.</p>
<p>Safe Preview turns off the page’s JavaScript and blocks internet (HTTP and HTTPS) resources. Navigation to external pages and form submissions are blocked in both modes.</p>
<p>Documents shown as Markdown do not load images from the internet. Scripts and external resources inside SVG files are not loaded either.</p>
<h2>Clipboard</h2>
<p>The app reads the clipboard only when you choose to paste, never automatically.</p>
<h2>Sharing and PDF</h2>
<p>Files and PDFs are passed to another app or person only when you share them.</p>
<h2>Deletion</h2>
<p>Deleting a file from the list removes the app’s copy. Clear Imported Files in Settings removes them all. Deleting the app removes all data stored in it.</p>
<h2>Information handled by Apple</h2>
<p>Apple processes purchases and downloads. If you allow sharing with developers in your device settings, Apple may provide the developer with anonymous crash reports and statistics.</p>
<h2>Children</h2>
<p>The app is not directed to children and does not collect data from them.</p>
<h2>This website and contacting us</h2>
<p>This website uses no analytics or ads. It is served by GitHub Pages, and GitHub may process access logs such as IP addresses.</p>
<p>If you email us, we use your address and message only to reply and resolve your request. Contact: <a href="mailto:%EMAIL%">%EMAIL%</a></p>
<h2>Changes</h2>
<p>If this policy changes, we will update this page and the date above.</p>"""
