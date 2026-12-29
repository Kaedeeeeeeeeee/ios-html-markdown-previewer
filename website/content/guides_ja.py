"""Japanese guide articles. build.py writes them to /ja/guide/<slug>/ and lists them on /ja/guide/.

The Files preview limits come from a published test on iOS 27.0.1 (linked in the article), not from our own device.
"""
INDEX_TITLE = "HTML・Markdownファイルの開き方ガイド"
INDEX_DESC = "iPhoneやiPadで、届いたHTMLファイルなどを開いて読むためのガイド一覧です。標準の機能でできることから説明します。"

GUIDES = [
    dict(
        slug="open-html-iphone",
        ct="guide_html_open",
        published="2026-12-29",
        modified="2026-12-29",
        title="iPhoneでHTMLファイルを開く方法（開けない・文字化けの対処つき）",
        desc="iPhoneに届いたHTMLファイルは、「ファイル」アプリに保存してタップすれば読めます。画像が出ない、ボタンが動かない、文字化けするときの原因と対処もまとめました。",
        body="""
<p><strong>iPhoneのHTMLファイルは、「ファイル」アプリに保存してタップすれば、アプリを追加しなくても開けます。</strong>文章を読むだけなら、これで足りることがほとんどです。ただし、このプレビューではボタンやグラフなどの動く部分が止まり、別のファイルになっている画像やデザインも表示されません。</p>

<h2>標準の「ファイル」アプリで開く</h2>
<h3>メールで届いたとき</h3>
<ol>
<li>「メール」で、添付ファイルを長押しします。</li>
<li>「“ファイル”に保存」を選び、保存先を決めます。</li>
<li>「ファイル」アプリを開き、保存したファイルをタップします。</li>
</ol>
<p>ほかのアプリで届いたファイルも、共有メニューに「“ファイル”に保存」があれば、同じように開けます。</p>
<h3>ZIPで届いたとき</h3>
<p>「ファイル」アプリでZIPを長押しして「展開」をタップするとフォルダができます。その中の、名前が<code>.html</code>で終わるファイルを開いてください。最初のページは<code>index.html</code>という名前になっていることが多いです。</p>

<h3>タップしても開けない、別のアプリが開くとき</h3>
<p>ファイルを長押しして「このアプリで開く」をタップし、「クイックルックでプレビュー」を選びます。クイックルックは、iPhoneに入っている標準のプレビュー機能です。</p>

<h2>標準のプレビューで見えるもの、見えないもの</h2>
<p>米国のHostsmith社が、iPhone 15（iOS 27.0.1）で試した結果を公開しています。まとめると次のとおりです。</p>
<table>
<thead><tr><th scope="col">HTMLの中身</th><th scope="col">「ファイル」のプレビュー</th></tr></thead>
<tbody>
<tr><th scope="row">文章</th><td>表示される</td></tr>
<tr><th scope="row">HTMLの中に書かれたデザイン</th><td>表示される</td></tr>
<tr><th scope="row">別ファイルの画像やCSS</th><td>表示されない</td></tr>
<tr><th scope="row">JavaScriptで動くボタンやゲーム</th><td>動かない</td></tr>
<tr><th scope="row">同じフォルダの別ページへのリンク</th><td>移動しない</td></tr>
</tbody>
</table>
<p>iOSのバージョンによって、結果が変わる可能性はあります。</p>

<h2>Safariで開けないのはなぜ？</h2>
<p>同じテストでは、「ファイル」の共有メニューにSafariは出てこず、iPhoneの中のHTMLファイルをSafariで開く方法は見つかっていません。パソコンのように、ファイルをブラウザに渡して開くことはできないと考えてください。</p>
<p>Safariで見たいときは、送り主にWebページとして公開してもらい、そのURLを開くのが確実です。人に見られて困る資料は、公開する前に閲覧できる人を絞れるか確かめましょう。</p>

<h2>うまく表示されないときの対処</h2>
<h3>文字化けする</h3>
<p>ファイルの文字コードと、読み取り方が合っていないのが原因です。HTMLの中に、文字コードの指定がないと起こりやすくなります。</p>
<p>送り主に、次の2つを頼んでください。</p>
<ol>
<li>ファイルをUTF-8で保存し直す。</li>
<li><code>&lt;head&gt;</code>のすぐ後ろに<code>&lt;meta charset="UTF-8"&gt;</code>を入れる。</li>
</ol>
<p>指定だけを書き足しても、ファイル自体が別の文字コードのままでは直りません。2つをそろえるのが大事です。</p>
<h3>画像が出ない、デザインが崩れる</h3>
<p>HTMLファイルには、画像やデザインが入っていないことがあります。HTMLだけが送られてきたなら、画像やCSSも含めたフォルダごと、ZIPで送ってもらいましょう。</p>
<p>標準のプレビューでは、展開したフォルダの中のHTMLを開いても、別ファイルの画像やCSSは表示されません。画像とデザインを1つのHTMLファイルに埋め込んでもらうか、下で紹介するような対応アプリを使います。</p>
<h3>ボタンを押しても動かない、グラフが出ない</h3>
<p>JavaScriptが止まっているためで、ファイルが壊れているとは限りません。動かす必要があるなら、公開されたURLをSafariで開くか、JavaScriptに対応したアプリを使います。</p>
<h3>HTMLの記号がそのまま並ぶ</h3>
<p>ファイル名の最後を見てください。<code>report.html.txt</code>のように<code>.txt</code>が付いていると、ただの文章として扱われます。<code>.html</code>で終わる名前に直してから、開き直します。</p>

<h2>読めればいいなら、PDFで送ってもらう</h2>
<p>請求書や報告書のように、内容を読めれば十分なものは、PDFで送り直してもらうのが早道です。パソコンのブラウザでHTMLを開き、印刷の画面からPDFとして保存してもらえば、画像もデザインも1つのファイルに収まります。</p>

<h2>届いたHTMLを開く前に</h2>
<p>心当たりのない相手から届いたHTMLファイルは開かないでください。ログイン画面に見せかけて、パスワードを入力させるものもあります。届いたファイルの中の画面には、パスワードやカード番号を入れないのが安全です。</p>

<h2>ZIPのまま、画像やグラフも一緒に見たいとき</h2>
<p>HTMLプレビューは、HTMLやZIPを開いて読むためのiPhone・iPadアプリです。ZIPの中のHTMLを、同梱の画像やCSSと一緒に表示し、JavaScriptで動くグラフも表示できます。1,000円の買い切りで、無料の体験版はありません。標準のプレビューで読めるファイルなら、買う必要はありません。</p>
<ul>
<li>ZIPは100MBまでです。展開後は合計300MB、5,000ファイルまでで、パスワード付きのZIPは開けません。</li>
<li>文字コードの指定がないHTMLは、このアプリでも文字化けすることがあります。指定が正しければ、Shift_JISのHTMLも読めます。</li>
<li>外部サイトへの移動とフォームの送信はできません。</li>
<li>アプリがファイルを開発者に送ることはありません。ただし、最初の設定ではHTMLの中のJavaScriptが動き、外部と通信することがあります。気になるファイルは通信を切って開き、「安全プレビュー」に切り替えてください。</li>
</ul>
""",
        sources=[
            ("Apple「iPhoneの『メール』でメールの添付ファイルをダウンロードする」", "https://support.apple.com/ja-jp/guide/iphone/iph7fe7a50a7/ios"),
            ("Apple「iPhoneの『ファイル』でファイルやフォルダを整理する」（ZIPの展開）", "https://support.apple.com/ja-jp/guide/iphone/iphab82e0798/ios"),
            ("Apple「iPhoneの『ファイル』でファイルやフォルダを検索する/表示する」", "https://support.apple.com/ja-jp/guide/iphone/iphe4bff8827/ios"),
            ("Hostsmith「How to Open an HTML File on iPhone or iPad (iOS 27 Test)」（英語。HTMLの公開サービスを運営する会社によるテスト）", "https://hostsmith.net/blog/open-html-file-on-iphone/"),
            ("W3C「HTMLで文字エンコーディングを指定する」", "https://www.w3.org/International/questions/qa-html-encoding-declarations.ja"),
        ],
    ),
]
