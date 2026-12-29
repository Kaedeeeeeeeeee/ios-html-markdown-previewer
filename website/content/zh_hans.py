LANG, PATH, LABEL, OG_LOCALE, STORE = "zh-Hans", "zh-hans", "简体中文", "zh_CN", "cn"
APP = "HTML 预览器"
PRICE = ("38", "CNY")
OG_ALT = "HTML 预览器图标和“收到的 HTML，直接当网页读”字样"
NOT_FOUND = "找不到这个页面。"
NAV = dict(skip="跳到正文", menu="菜单", lang="语言", files="支持的文件", open="打开方法",
           support="使用帮助", privacy="隐私政策", contact="联系我们")
META = {
    "home": ("HTML 预览器｜在 iPhone 上打开 HTML、Markdown 和 ZIP 文件",
             "HTML 预览器可以在 iPhone 和 iPad 上打开邮件、聊天里收到的 HTML、Markdown、ZIP、JSON、CSV 等文件。一次买断，无广告，无需注册，支持 iOS 17 及以上。"),
    "support": ("HTML 预览器使用帮助｜打不开、乱码、图片不显示怎么办",
                "iPhone 和 iPad 应用“HTML 预览器”的使用帮助：文件打不开、出现乱码、图片或样式不显示、ZIP 限制、导出 PDF，以及联系方式。"),
    "privacy": ("HTML 预览器隐私政策",
                "说明 HTML 预览器把文件存在哪里、HTML 文件会产生哪些网络请求，以及怎样删除数据。App 不收集数据，也不上传你的文件。"),
}
LEAD = "HTML 预览器是一款 iPhone 和 iPad 应用，能把收到的 HTML 文件像在浏览器里一样显示成网页。Markdown、ZIP、JSON、CSV 等文件也能用它读。"
FACTS = "¥38 一次买断 · 需要 iOS 17 / iPadOS 17 或以上 · 无广告，无需注册"

FAQ = [
    ("支持哪些设备？", "支持 iOS 17 及以上的 iPhone 和 iPadOS 17 及以上的 iPad。界面语言有简体中文、繁体中文、日语和英语。"),
    ("需要订阅或额外付费吗？", "不需要。在 App Store 购买一次（中国大陆区 ¥38）就能使用全部功能，没有订阅，也没有 App 内购买。"),
    ("需要注册账号吗？", "不需要。App 没有账号系统，也没有广告。"),
    ("打开的文件存在哪里？", "App 会复制一份，保存在你的 iPhone 或 iPad 上，原文件不会改变。App 不会把文件发送给开发者。"),
    ("和 iPhone 自带的预览有什么不同？", "只是偶尔看一眼简单的 HTML，自带的预览可能就够了。HTML 预览器更适合这些情况：连同图片和样式一起打开 ZIP 报告、在文档里搜索、按目录跳转、接着上次的位置读，以及导出 PDF。"),
    ("可以编辑文件吗？", "不可以，它是阅读工具。你可以分享原文件，也可以把 HTML 和 Markdown 导出为 PDF。"),
    ("可以打开网址吗？", "不可以，网址请用 Safari 等浏览器打开。这个 App 打开的是文件，以及你粘贴进来的 HTML 等文本。"),
    ("没有网络能用吗？", "可以。已经导入的文件不联网也能读，Markdown 里的公式和 Mermaid 图表也能离线显示。如果 HTML 用到了网上的图片或脚本，这些部分仍然需要联网。"),
]


def home(faq):
    return f"""<main id="main">
<section class="hero"><div class="wrap">
<div class="hero-copy">
<h1>收到的 HTML，直接当网页读</h1>
<p class="lead">{LEAD}</p>
<a class="get" href="%STORE%">前往 App Store</a>
<p class="facts">{FACTS}</p>
</div>
<div class="stage">
<pre class="raw sheet" aria-hidden="true">weekly-report.html

&lt;<b>h1</b>&gt;项目周报&lt;/<b>h1</b>&gt;
&lt;<b>section</b> class=<i>"stats"</i>&gt;
  &lt;<b>p</b>&gt;12 已完成&lt;/<b>p</b>&gt;
  &lt;<b>p</b>&gt;3 待审核&lt;/<b>p</b>&gt;
  &lt;<b>p</b>&gt;5 下周计划&lt;/<b>p</b>&gt;
&lt;/<b>section</b>&gt;</pre>
<div class="view"><img src="%UP%assets/zh-hans-html.webp" width="640" height="1392" alt="在 App 中打开的 HTML 周报，显示为带有数量汇总和柱状图的网页"></div>
</div>
</div></section>

<section class="band" id="files"><div class="wrap">
<h2>能打开哪些文件</h2>
<p class="intro">除了 HTML，工作和开发中常收到的几种格式也能读。</p>
<div class="tablewrap"><table class="stack">
<thead><tr><th>格式和扩展名</th><th>怎样显示</th><th>使用前请留意</th></tr></thead>
<tbody>
<tr><th scope="row">HTML<span class="ext">.html .htm</span></th><td>显示为网页，保留布局、图形和动画</td><td>可以选择是否运行 JavaScript</td></tr>
<tr><th scope="row">ZIP<span class="ext">.zip</span></th><td>连同包里的 CSS 和图片，显示其中的 HTML 或 Markdown，可切换多个页面</td><td>最大 100 MB；解压后合计不超过 300 MB、5,000 个文件。不支持带密码的压缩包</td></tr>
<tr><th scope="row">Markdown<span class="ext">.md .markdown</span></th><td>显示标题、表格、高亮代码、公式和 Mermaid 图表</td><td>不加载网上的图片</td></tr>
<tr><th scope="row">JSON<span class="ext">.json</span></th><td>可展开的层级结构，以及带行号的源码</td><td>结构显示支持到 2 MB。不支持带注释的 JSONC</td></tr>
<tr><th scope="row">YAML<span class="ext">.yaml .yml</span></th><td>与 JSON 相同的结构和源码显示，可切换多个文档</td><td>结构显示支持到 2 MB</td></tr>
<tr><th scope="row">CSV、TSV<span class="ext">.csv .tsv</span></th><td>显示为表格，数字列右对齐</td><td>表格显示前 500 行，其余内容可在“原始文本”中查看</td></tr>
<tr><th scope="row">Mermaid<span class="ext">.mmd .mermaid</span></th><td>绘制流程图、时序图等</td><td>不联网也能显示</td></tr>
<tr><th scope="row">SVG<span class="ext">.svg</span></th><td>显示为图片</td><td>不加载 SVG 中的脚本和外部资源</td></tr>
</tbody></table></div>
<p class="note">不支持 Word、Excel 和 PDF 文件。</p>
</div></section>

<section class="band tint" id="open"><div class="wrap">
<h2>从收到文件的地方打开</h2>
<p class="intro">如果共享菜单里没有 HTML 预览器，先把文件存到“文件”，再从 App 里选择。</p>
<div class="ways">
<div class="sheet"><h3>文件在“文件”App 里</h3><ol><li>在 HTML 预览器中轻点<span class="menu">“打开文件”</span>。ZIP 请选<span class="menu">“打开 ZIP 包”</span>。</li><li>选择文件，可以一次选多个。</li></ol></div>
<div class="sheet"><h3>邮件附件</h3><ol><li>打开或长按附件，调出共享菜单。</li><li>选择 HTML 预览器。如果没有，就选<span class="menu">“存储到‘文件’”</span>，再从 App 中打开。</li></ol></div>
<div class="sheet"><h3>LINE 等聊天应用</h3><ol><li>在聊天中打开文件，调出共享菜单。</li><li>选择 HTML 预览器或<span class="menu">“存储到‘文件’”</span>。</li></ol><p>有些聊天应用只在一段时间内保留文件，需要的文件请及早保存。</p></div>
<div class="sheet"><h3>复制的 HTML 或文本</h3><ol><li>轻点<span class="menu">“粘贴预览”</span>。</li><li>粘贴 HTML、Markdown、JSON 或 YAML 内容，再轻点<span class="menu">“预览”</span>。</li></ol><p>AI 聊天生成的 HTML，也可以这样马上看到效果。</p></div>
</div>
<p class="note">也可以通过隔空投送或其他 App 打开。菜单的名称和位置会随 iOS 和来源 App 的版本而不同。</p>
</div></section>

<section class="band"><div class="wrap">
<h2>显示不正常时</h2>
<div class="fix" style="margin-top:36px">
<div><div><h3>出现乱码</h3><p class="sample">鎶ヤ环鍗� → <b>报价单</b></p></div><div><p>原因是文件的编码和读取时使用的编码不一致。HTML 里没有写 <code>&lt;meta charset="UTF-8"&gt;</code> 时更容易出现。</p><p>最可靠的办法是把文件重新保存为 UTF-8，HTML 还要加上这一行。只要编码声明正确，GBK 的 HTML 也能直接读。</p><p>Markdown、CSV 和 YAML 支持 UTF-8 和 UTF-16，JSON 支持 UTF-8。GBK 等其他编码的 CSV 或文本，请先转换成 UTF-8 再打开。</p></div></div>
<div><div><h3>图片不显示，排版错乱</h3><pre class="tree" aria-label="打包成 ZIP 的文件夹示例">report.zip
├ index.html
├ css/style.css
└ images/chart.png</pre></div><div><p>如果 HTML 用 <code>images/chart.png</code> 这样的相对路径引用了别的 CSS 或图片，只打开 HTML 本身是显示不出来的。</p><p>请保持文件夹结构不变，把 HTML、CSS 和图片打包成一个 ZIP 再打开。最外层的 <code>index.html</code> 会优先作为首页。</p></div></div>
<div><div><h3>按钮或图表没有反应</h3></div><div><p>“安全预览”会停用网页的 JavaScript。如果文件可信，请在屏幕下方的模式菜单中选择“交互模式”。</p><p>两种模式都会阻止跳转到外部网站和提交表单。</p></div></div>
</div>
<p class="note"><a href="%UP%zh-hans/support/">更多解决办法见使用帮助</a></p>
</div></section>

<section class="band tint" id="privacy"><div class="wrap">
<h2>文件会离开我的设备吗？</h2>
<p class="intro">App 不会上传你的文件，处理和保存都在 iPhone 或 iPad 上进行。不过，HTML 文件自身可能会联网。</p>
<div class="tablewrap"><table class="stack">
<thead><tr><th>HTML 预览模式</th><th>网页的 JavaScript</th><th>网上的图片等资源</th></tr></thead>
<tbody>
<tr><th scope="row">交互模式<br>（默认）</th><td data-l="网页的 JavaScript">运行</td><td data-l="网上的图片等资源">加载，网页脚本也可能联网</td></tr>
<tr><th scope="row">安全预览</th><td data-l="网页的 JavaScript">停用</td><td data-l="网上的图片等资源">阻止</td></tr>
</tbody></table></div>
<p class="note">对来历不明的 HTML，建议先断开网络再打开，切换到“安全预览”后再读。每个文件会记住所选的模式。<a href="%UP%zh-hans/privacy/">隐私政策</a></p>
</div></section>

<section class="band"><div class="wrap">
<h2>长文档和数据，都更好读</h2>
<div class="shots" style="margin-top:36px">
<figure><div class="crop"><img loading="lazy" src="%UP%assets/zh-hans-markdown.webp" width="640" height="1392" alt="Markdown 开发笔记，显示高亮的 Swift 代码和数学公式"></div><figcaption><b>Markdown</b>轻点一下就能复制代码，字号和行距可以调整。</figcaption></figure>
<figure><div class="crop"><img loading="lazy" src="%UP%assets/zh-hans-json.webp" width="640" height="1392" alt="JSON 结构视图，按层级排列键和值"></div><figcaption><b>JSON、YAML</b>可以搜索键和值，位数很多的 ID 也不会被舍入。</figcaption></figure>
<figure><div class="crop"><img loading="lazy" src="%UP%assets/zh-hans-csv.webp" width="640" height="1391" alt="CSV 表格，数字列右对齐"></div><figcaption><b>CSV、TSV</b>自动识别分隔符，可以横向滚动查看。</figcaption></figure>
<figure><div class="crop"><img loading="lazy" src="%UP%assets/zh-hans-mermaid.webp" width="640" height="1391" alt="由 Mermaid 文件绘制的流程图"></div><figcaption><b>Mermaid</b>用文字写成的图表，不联网也能画出来。</figcaption></figure>
</div>
<div class="wide">
<div class="crop"><img loading="lazy" src="%UP%assets/zh-hans-ipad.webp" width="1200" height="1601" alt="在 iPad 上打开的 CSV 表格，任务、模型、准确率等列在大屏幕上排开"></div>
<div><h3>读到哪里、常用什么，都留着</h3>
<ul class="plain">
<li>HTML 和 Markdown 支持文内搜索和标题目录</li>
<li>记住上次的位置，下次接着读</li>
<li>置顶常用文件，修改显示名称，按文件名搜索</li>
<li>把 HTML 和 Markdown 导出为 PDF，也可以分享原文件或 ZIP</li>
<li>在 iPad 上并排显示列表和文档</li>
</ul></div>
</div>
</div></section>

<section class="band tint"><div class="wrap price">
<div><h2>一次买断</h2><p class="big" style="margin-top:18px">¥38</p></div>
<div><ul class="plain"><li>购买一次，使用全部功能</li><li>没有订阅、App 内购买和广告</li><li>没有免费试用，购买前请先看上面的支持格式和限制</li></ul><p class="note">中国大陆区 App Store 价格（截至 2026 年 12 月 29 日），其他地区价格不同。</p></div>
</div></section>

<section class="band"><div class="wrap">
<h2>常见问题</h2>
{faq(FAQ)}
</div></section>

<section class="end"><div class="wrap">
<h2>收到 HTML，不用等回到电脑前</h2>
<p class="lead">在 iPhone 上就能打开来读。遇到问题，请看<a href="%UP%zh-hans/support/">使用帮助</a>，或<a href="mailto:%EMAIL%">发邮件</a>告诉我们。</p>
<a class="get" href="%STORE%">前往 App Store</a>
<p class="facts">{FACTS}</p>
</div></section>
</main>"""


SUPPORT = [
    ("文件打不开", "<p>请先确认扩展名。支持 .html、.htm、.md、.markdown、.json、.yaml、.yml、.csv、.tsv、.mmd、.mermaid、.svg 和 .zip。</p><p>如果无法从共享菜单打开，请先选择“存储到‘文件’”，再用 App 里的“打开文件”选择。ZIP 请用“打开 ZIP 包”。</p>"),
    ("出现乱码", "<p>原因是文件的编码。最可靠的办法是请制作者重新保存为 UTF-8。</p><ul><li>HTML：还要在 &lt;head&gt; 里加上 <code>&lt;meta charset=\"UTF-8\"&gt;</code>。如果用的是 GBK 等其他编码，只要声明正确也能直接读。</li><li>Markdown、CSV、YAML、Mermaid：保存为 UTF-8 或 UTF-16。</li><li>JSON：保存为 UTF-8。</li></ul><p>如果提示“无法将……解码为文本”，也用同样的办法解决。</p>"),
    ("图片或样式不显示", "<p>只导入一个 HTML 文件时，同一文件夹里的 CSS 和图片不会一起导入。请保持文件夹结构，打包成一个 ZIP 再打开。</p><p>路径要用 <code>images/chart.png</code> 这样的相对路径。<code>C:\\report\\chart.png</code> 这种指向电脑内部位置的路径无法使用。</p><p>如果是网上的图片不显示，请检查网络和预览模式，“安全预览”不会加载它们。Markdown 在任何情况下都不加载网上的图片。</p>"),
    ("ZIP 打不开", "<p>请确认：</p><ul><li>里面有 HTML 或 Markdown 文件</li><li>ZIP 不超过 100 MB，解压后合计不超过 300 MB</li><li>文件不超过 5,000 个，每个不超过 100 MB</li><li>没有设置密码</li></ul><p>首先显示的是最外层的 index.html。如果没有，会依次寻找其他 HTML 和 Markdown 文件。</p>"),
    ("按钮或图表没有反应", "<p>请在屏幕下方的模式菜单中选择“交互模式”。建议只对可信的文件使用。</p><p>两种模式都不能跳转到外部网站，也不能提交表单。需要与服务器配合的网页可能无法正常工作。</p>"),
    ("点了链接没有打开", "<p>为了安全，App 会阻止跳转到外部网站。在 Markdown 中轻点链接可以复制网址，再粘贴到 Safari 打开。ZIP 内页面之间的链接可以正常跳转。</p>"),
    ("CSV 只显示了一部分", "<p>表格显示前 500 行。在模式菜单中选择“原始文本”，可以查看其余内容。</p>"),
    ("JSON 的结构不显示", "<p>如果有语法错误，App 会指出所在的行和列。不支持带注释或末尾逗号的 JSONC。超过 2 MB 的文件只显示部分源码。</p>"),
    ("怎样导出 PDF？", "<p>打开 HTML 或 Markdown，轻点分享按钮，选择“导出 PDF”。请等页面加载完再操作。“原始文本”模式下不能导出，会动的内容在 PDF 中是静止的。</p>"),
    ("怎样删除导入的文件？", "<p>在列表中向左轻扫文件即可删除。要全部删除，请前往“设置”，选择“清除已导入文件”。删除的只是 App 里的副本，“文件”等处的原文件会保留。</p>"),
]


def support(faq):
    return f"""<h1>使用帮助</h1>
<p>在 iPhone 和 iPad 上用 HTML 预览器打开文件遇到问题时，可以先看这里的解决办法。</p>
<h2>遇到问题时</h2>
{faq(SUPPORT)}
<h2>联系我们</h2>
<p>如果还是没有解决，请发邮件到 <a href="mailto:%EMAIL%">%EMAIL%</a>。附上这些信息，会更容易找到原因：</p>
<ul><li>App 版本，以及 iOS 或 iPadOS 版本</li><li>设备型号</li><li>文件扩展名，以及从哪个 App 打开</li><li>当时的预览模式和显示的提示</li></ul>
<p>请不要发送含有个人信息或机密内容的文件。</p>
<p><a href="https://gist.github.com/Kaedeeeeeeeeee/394a005738e00a0f72bf9bd3a5abd59c">以前的支持页面（英文，GitHub）</a></p>"""


def privacy():
    return """<h1>隐私政策</h1>
<p class="date">最后更新：2026 年 12 月 29 日（对应 App 1.9.0 版）</p>
<p>HTML 预览器在你的设备上显示收到的文件。开发者不会通过 App 收集数据。</p>
<h2>我们不收集什么</h2>
<p>App 没有账号、广告、使用统计和跟踪功能。文件内容、文件名和使用记录都不会发送给开发者。</p>
<h2>保存在设备上的内容</h2>
<ul><li>打开过的文件的副本，以及 ZIP 解压后的内容</li><li>通过粘贴创建的文档</li><li>文件的显示名称、置顶状态、打开时间、预览模式和阅读位置</li><li>字号等显示设置</li><li>阅读次数和日期，只用来决定何时邀请你在 App Store 评分</li></ul>
<p>这些内容保存在 App 自己的存储空间里。如果你用 iCloud 等方式备份整台设备，备份中可能包含这些内容。备份可以在 iOS 设置中管理。</p>
<h2>HTML 文件产生的网络请求</h2>
<p>新导入的 HTML 会以“交互模式”打开。在这个模式下，网页的 JavaScript 会运行，并从网上加载图片、脚本等资源，提供这些资源的服务器会收到你的 IP 地址等信息。网页脚本也可能把网页内容或你输入的内容发送到别处。这是 HTML 文件自身的行为，开发者不会收到这些数据。</p>
<p>切换到“安全预览”后，会停用网页的 JavaScript，并阻止网上（HTTP 和 HTTPS）的资源。两种模式都会阻止跳转到外部页面和提交表单。</p>
<p>以 Markdown 显示的文档不会加载网上的图片。SVG 中的脚本和外部资源也不会加载。</p>
<h2>剪贴板</h2>
<p>只有在你执行粘贴操作时，App 才会读取剪贴板，不会自动读取。</p>
<h2>分享和 PDF</h2>
<p>只有在你执行分享操作时，文件或 PDF 才会交给你选择的 App 或对象。</p>
<h2>删除</h2>
<p>从列表中删除文件，会删除 App 里的副本。也可以用“设置”中的“清除已导入文件”一次全部删除。删除 App 后，其中的所有数据都会被删除。</p>
<h2>由 Apple 处理的信息</h2>
<p>购买和下载由 Apple 处理。如果你在设备设置中允许与开发者共享，Apple 可能会向开发者提供匿名的崩溃信息和统计数据。</p>
<h2>儿童</h2>
<p>这个 App 不是面向儿童设计的，也不收集儿童的数据。</p>
<h2>本网站与联系我们</h2>
<p>本网站不使用访问统计和广告。网站由 GitHub Pages 提供，GitHub 可能会处理 IP 地址等访问记录。</p>
<p>如果你发邮件联系我们，邮箱地址和邮件内容只用于回复和处理问题。联系方式：<a href="mailto:%EMAIL%">%EMAIL%</a></p>
<h2>变更</h2>
<p>内容有变化时，我们会更新本页和最后更新日期。</p>"""
