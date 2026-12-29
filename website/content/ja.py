LANG, PATH, LABEL, OG_LOCALE, STORE = "ja", "ja", "日本語", "ja_JP", "jp"
APP = "HTMLプレビュー"
PRICE = ("1000", "JPY")
OG_ALT = "HTMLプレビューのアイコンと「届いたHTMLを、読めるページに。」の文字"
NOT_FOUND = "ページが見つかりません。"
NAV = dict(skip="本文へ", menu="メニュー", lang="言語", files="開けるファイル", open="開き方",
           support="サポート", privacy="プライバシーポリシー", contact="お問い合わせ")
META = {
    "home": ("HTMLプレビュー｜iPhoneでHTML・Markdown・ZIPを開くアプリ",
             "HTMLプレビューは、メールやLINEで届いたHTML、Markdown、ZIP、JSON、CSVなどをiPhone・iPadで開いて読むアプリです。1,000円の買い切り、広告・登録なし。iOS 17以降。"),
    "support": ("HTMLプレビュー サポート｜開けない・文字化け・画像が出ないとき",
                "iPhone・iPadアプリ「HTMLプレビュー」の使い方と、ファイルが開けない、文字化けする、画像やデザインが表示されないときの対処、お問い合わせ先です。"),
    "privacy": ("HTMLプレビュー プライバシーポリシー",
                "HTMLプレビューが扱うファイルの保存場所、HTMLが行う通信、削除の方法についての説明です。アプリはデータを収集せず、ファイルを開発者に送信しません。"),
}
LEAD = "HTMLプレビューは、メールやLINEで届いたHTMLファイルを、ブラウザで見るようなページとして表示するiPhone・iPadアプリです。Markdown、ZIP、JSON、CSVなども、同じアプリで読めます。"
FACTS = "1,000円（買い切り）・iOS 17／iPadOS 17以降・広告なし、登録不要"

FAQ = [
    ("どの機種で使えますか？", "iOS 17以降のiPhoneと、iPadOS 17以降のiPadで使えます。表示言語は日本語、英語、中国語（簡体字・繁体字）です。"),
    ("月額料金や追加の購入はありますか？", "ありません。App Storeで1,000円で購入すると、すべての機能を使えます。サブスクリプションもアプリ内課金もありません。"),
    ("会員登録は必要ですか？", "必要ありません。アカウントの仕組み自体がなく、広告もありません。"),
    ("開いたファイルはどこに保存されますか？", "アプリの中にコピーが作られ、お使いのiPhoneやiPadに保存されます。元のファイルは変わりません。アプリがファイルを開発者のサーバーに送ることもありません。"),
    ("iPhone標準のプレビューと何が違いますか？", "簡単なHTMLを一度見るだけなら、標準のプレビューで足りることもあります。HTMLプレビューは、ZIPのまま届いたレポートを画像やデザインごと開く、文書内を検索する、目次から移動する、前回の続きから読む、PDFに書き出すといった使い方に向いています。"),
    ("ファイルを編集できますか？", "できません。読むためのアプリです。元のファイルを共有したり、HTMLとMarkdownをPDFに書き出したりすることはできます。"),
    ("WebページのURLを開けますか？", "開けません。URLはSafariなどのブラウザで開いてください。このアプリで開けるのは、ファイルと、貼り付けたHTMLなどのテキストです。"),
    ("オフラインでも使えますか？", "はい。端末に取り込んだファイルは通信なしで読めます。Markdownの数式やMermaid図もオフラインで表示します。ただし、HTMLがインターネット上の画像やスクリプトを使っている場合、その部分の表示には通信が必要です。"),
]


def home(faq):
    return f"""<main id="main">
<section class="hero"><div class="wrap">
<div class="hero-copy">
<h1>届いたHTMLを、読めるページに。</h1>
<p class="lead">{LEAD}</p>
<a class="get" href="%STORE%">App Storeで見る</a>
<p class="facts">{FACTS}</p>
</div>
<div class="stage">
<pre class="raw sheet" aria-hidden="true">weekly-report.html

&lt;<b>h1</b>&gt;プロジェクト週報&lt;/<b>h1</b>&gt;
&lt;<b>section</b> class=<i>"stats"</i>&gt;
  &lt;<b>p</b>&gt;12 完了&lt;/<b>p</b>&gt;
  &lt;<b>p</b>&gt;3 レビュー中&lt;/<b>p</b>&gt;
  &lt;<b>p</b>&gt;5 来週の予定&lt;/<b>p</b>&gt;
&lt;/<b>section</b>&gt;</pre>
<div class="view"><img src="%UP%assets/ja-html.webp" width="640" height="1392" alt="アプリで開いたHTMLの週報。件数のまとめと棒グラフがページとして表示されている"></div>
</div>
</div></section>

<section class="band" id="files"><div class="wrap">
<h2>開けるファイル</h2>
<p class="intro">HTMLだけでなく、仕事や開発でよく届く形式をまとめて読めます。</p>
<div class="tablewrap"><table class="stack">
<thead><tr><th>形式と拡張子</th><th>表示のしかた</th><th>知っておきたいこと</th></tr></thead>
<tbody>
<tr><th scope="row">HTML<span class="ext">.html .htm</span></th><td>レイアウト、グラフィック、アニメーションをページとして表示</td><td>JavaScriptを動かすかどうかを選べます</td></tr>
<tr><th scope="row">ZIP<span class="ext">.zip</span></th><td>中のHTMLやMarkdownを、同梱のCSSや画像と一緒に表示。複数のページも切り替え可能</td><td>100MBまで。展開後は合計300MB、5,000ファイルまで。パスワード付きは非対応</td></tr>
<tr><th scope="row">Markdown<span class="ext">.md .markdown</span></th><td>見出し、表、色分けしたコード、数式、Mermaid図を表示</td><td>インターネット上の画像は読み込みません</td></tr>
<tr><th scope="row">JSON<span class="ext">.json</span></th><td>入れ子を開閉できる一覧と、行番号付きのソース</td><td>構造の表示は2MBまで。コメント付きのJSONCは非対応</td></tr>
<tr><th scope="row">YAML<span class="ext">.yaml .yml</span></th><td>JSONと同じ一覧とソース。複数の文書も切り替え可能</td><td>構造の表示は2MBまで</td></tr>
<tr><th scope="row">CSV・TSV<span class="ext">.csv .tsv</span></th><td>表として表示し、数値の列は右揃え</td><td>表に出るのは先頭の500行。残りは「生テキスト」で確認</td></tr>
<tr><th scope="row">Mermaid<span class="ext">.mmd .mermaid</span></th><td>フローチャートやシーケンス図を描画</td><td>通信なしで表示</td></tr>
<tr><th scope="row">SVG<span class="ext">.svg</span></th><td>画像として表示</td><td>SVG内のスクリプトや外部の素材は読み込みません</td></tr>
</tbody></table></div>
<p class="note">Word、Excel、PDFのファイルは開けません。</p>
</div></section>

<section class="band tint" id="open"><div class="wrap">
<h2>届いた場所から開く</h2>
<p class="intro">共有メニューにHTMLプレビューが出ないときは、いったん「ファイル」に保存すれば、アプリの中から選べます。</p>
<div class="ways">
<div class="sheet"><h3>「ファイル」にあるとき</h3><ol><li>HTMLプレビューで<span class="menu">「ファイルを開く」</span>をタップします。ZIPなら<span class="menu">「ZIPパッケージを開く」</span>です。</li><li>ファイルを選びます。まとめて選ぶこともできます。</li></ol></div>
<div class="sheet"><h3>メールの添付ファイル</h3><ol><li>添付ファイルを開くか長押しして、共有メニューを出します。</li><li>HTMLプレビューを選びます。見当たらなければ<span class="menu">「“ファイル”に保存」</span>を選び、アプリから開きます。</li></ol></div>
<div class="sheet"><h3>LINEで届いたファイル</h3><ol><li>トークでファイルを開き、共有メニューを出します。</li><li>HTMLプレビュー、または<span class="menu">「“ファイル”に保存」</span>を選びます。</li></ol><p>LINEのファイルには保存期間があるので、早めに保存しておくと安心です。</p></div>
<div class="sheet"><h3>コピーしたHTMLやテキスト</h3><ol><li><span class="menu">「貼り付けてプレビュー」</span>をタップします。</li><li>HTML、Markdown、JSON、YAMLの内容を貼り付けて<span class="menu">「プレビュー」</span>をタップします。</li></ol><p>AIチャットなどが出力したHTMLも、そのまま確かめられます。</p></div>
</div>
<p class="note">AirDropやほかのアプリからも開けます。メニューの名前や並びは、iOSと送り元のアプリのバージョンによって変わります。</p>
</div></section>

<section class="band"><div class="wrap">
<h2>うまく表示されないとき</h2>
<div class="fix" style="margin-top:36px">
<div><div><h3>文字化けする</h3><p class="sample">隕狗ｩ肴嶌 → <b>見積書</b></p></div><div><p>ファイルの文字コードと、読み取り方が合っていないのが原因です。HTMLの中に<code>&lt;meta charset="UTF-8"&gt;</code>のような指定がないと起こりやすくなります。</p><p>確実なのは、ファイルをUTF-8で保存し直し、HTMLなら上の指定も入れてもらうことです。指定が正しければ、Shift_JISのHTMLもそのまま読めます。</p><p>Markdown、CSV、YAMLはUTF-8とUTF-16、JSONはUTF-8に対応しています。Shift_JISのCSVなどは、UTF-8に変換してから開いてください。</p></div></div>
<div><div><h3>画像が出ない、デザインが崩れる</h3><pre class="tree" aria-label="ZIPにまとめるフォルダの例">report.zip
├ index.html
├ css/style.css
└ images/chart.png</pre></div><div><p>HTMLが別ファイルのCSSや画像を<code>images/chart.png</code>のような相対パスで参照していると、HTMLだけを開いても表示できません。</p><p>フォルダの並びを変えずに、HTML、CSS、画像を一つのZIPにまとめて開いてください。最初に開くページは、いちばん上の階層の<code>index.html</code>が優先されます。</p></div></div>
<div><div><h3>ボタンやグラフが動かない</h3></div><div><p>「安全プレビュー」では、ページのJavaScriptを止めています。信頼できるファイルなら、画面下のモード切り替えから「インタラクティブ」を選んでください。</p><p>外部サイトへの移動とフォームの送信は、どちらのモードでもブロックします。</p></div></div>
</div>
<p class="note"><a href="%UP%ja/support/">そのほかの対処はサポートページへ</a><br><a href="%UP%ja/guide/open-html-iphone/">アプリなしで開く方法は「iPhoneでHTMLファイルを開く方法」へ</a></p>
</div></section>

<section class="band tint" id="privacy"><div class="wrap">
<h2>ファイルは端末の外に出る？</h2>
<p class="intro">アプリがファイルをアップロードすることはありません。表示の処理も保存も、iPhoneやiPadの中で行います。ただし、HTMLそのものが通信することはあります。</p>
<div class="tablewrap"><table class="stack">
<thead><tr><th>HTMLの表示モード</th><th>ページのJavaScript</th><th>インターネット上の画像など</th></tr></thead>
<tbody>
<tr><th scope="row">インタラクティブ<br>（最初の設定）</th><td data-l="ページのJavaScript">動く</td><td data-l="インターネット上の画像など">読み込む。ページのスクリプトが通信することもある</td></tr>
<tr><th scope="row">安全プレビュー</th><td data-l="ページのJavaScript">止める</td><td data-l="インターネット上の画像など">ブロックする</td></tr>
</tbody></table></div>
<p class="note">送り主がわからないHTMLは、通信を切った状態で開き、「安全プレビュー」に切り替えてから読むと安心です。選んだモードはファイルごとに保存されます。<a href="%UP%ja/privacy/">プライバシーポリシー</a></p>
</div></section>

<section class="band"><div class="wrap">
<h2>長い文書も、データも、読みやすく</h2>
<div class="shots" style="margin-top:36px">
<figure><div class="crop"><img loading="lazy" src="%UP%assets/ja-markdown.webp" width="640" height="1392" alt="Markdownの開発ノート。色分けされたSwiftコードと数式が表示されている"></div><figcaption><b>Markdown</b>コードはワンタップでコピー。文字サイズと行間も変えられます。</figcaption></figure>
<figure><div class="crop"><img loading="lazy" src="%UP%assets/ja-json.webp" width="640" height="1392" alt="JSONの構造表示。キーと値が階層になって並んでいる"></div><figcaption><b>JSON・YAML</b>キーや値で検索でき、桁の多いIDも丸めずに表示します。</figcaption></figure>
<figure><div class="crop"><img loading="lazy" src="%UP%assets/ja-csv.webp" width="640" height="1391" alt="CSVの表。数値の列が右揃えで表示されている"></div><figcaption><b>CSV・TSV</b>区切り文字は自動で判別。横にスクロールして読めます。</figcaption></figure>
<figure><div class="crop"><img loading="lazy" src="%UP%assets/ja-mermaid.webp" width="640" height="1391" alt="Mermaidファイルから描かれたフローチャート"></div><figcaption><b>Mermaid</b>テキストで書かれた図を、通信なしで描画します。</figcaption></figure>
</div>
<div class="wide">
<div class="crop"><img loading="lazy" src="%UP%assets/ja-ipad.webp" width="1200" height="1601" alt="iPadで開いたCSVの表。タスク、モデル、正答率などの列が広い画面に並んでいる"></div>
<div><h3>読みかけも、よく使うファイルも</h3>
<ul class="plain">
<li>HTMLとMarkdownは、文書内の検索と見出しの目次に対応</li>
<li>閉じた位置を覚えて、次は続きから表示</li>
<li>よく使うファイルは一覧の上に固定。名前の変更やファイル名での検索も可能</li>
<li>HTMLとMarkdownをPDFに書き出し。元のファイルやZIPの共有もできます</li>
<li>iPadでは一覧と文書を並べて表示</li>
</ul></div>
</div>
</div></section>

<section class="band tint"><div class="wrap price">
<div><h2>買い切りです</h2><p class="big" style="margin-top:18px">1,000円</p></div>
<div><ul class="plain"><li>一度の購入で、すべての機能を使えます</li><li>サブスクリプション、アプリ内課金、広告はありません</li><li>無料の体験版はありません。対応形式と制限は、上の表で確かめてからご購入ください</li></ul><p class="note">日本のApp Storeでの価格です（2026年12月29日時点）。</p></div>
</div></section>

<section class="band"><div class="wrap">
<h2>よくある質問</h2>
{faq(FAQ)}
</div></section>

<section class="end"><div class="wrap">
<h2>「開けない」と返信する前に。</h2>
<p class="lead">届いたファイルを、その場でiPhoneで読めます。困ったときは<a href="%UP%ja/support/">サポートページ</a>か<a href="mailto:%EMAIL%">メール</a>でお知らせください。</p>
<a class="get" href="%STORE%">App Storeで見る</a>
<p class="facts">{FACTS}</p>
</div></section>
</main>"""


SUPPORT = [
    ("ファイルが開けません", "<p>まず拡張子を確かめてください。開けるのは.html、.htm、.md、.markdown、.json、.yaml、.yml、.csv、.tsv、.mmd、.mermaid、.svg、.zipです。</p><p>共有メニューから開けないときは、「“ファイル”に保存」を選んでから、アプリの「ファイルを開く」で選んでください。ZIPは「ZIPパッケージを開く」を使います。</p>"),
    ("文字化けします", "<p>ファイルの文字コードが原因です。作成した人に、UTF-8で保存し直してもらうのが確実です。</p><ul><li>HTML：先頭の&lt;head&gt;の中に<code>&lt;meta charset=\"UTF-8\"&gt;</code>も入れてください。Shift_JISやEUC-JPのHTMLも、文字コードの指定が正しければそのまま読めます。</li><li>Markdown、CSV、YAML、Mermaid：UTF-8またはUTF-16で保存してください。</li><li>JSON：UTF-8で保存してください。</li></ul><p>「テキストとしてデコードできません」と表示されるときも、同じ方法で直せます。</p>"),
    ("画像やデザインが表示されません", "<p>HTMLファイル一つだけを取り込むと、同じフォルダにあったCSSや画像は一緒に取り込まれません。フォルダの並びを保ったまま一つのZIPにまとめて開いてください。</p><p>パスは<code>images/chart.png</code>のような相対パスにします。<code>C:\\report\\chart.png</code>のような、パソコン内の場所を指すパスは使えません。</p><p>インターネット上の画像が出ないときは、通信と表示モードを確認してください。「安全プレビュー」では読み込みません。Markdownでは、どの場合もインターネット上の画像を読み込みません。</p>"),
    ("ZIPが開けません", "<p>次の条件を確かめてください。</p><ul><li>中にHTMLかMarkdownのファイルが入っている</li><li>ZIPが100MB以下で、展開後の合計が300MB以下</li><li>中のファイルが5,000個以下で、一つ100MB以下</li><li>パスワードが付いていない</li></ul><p>最初に表示するのは、いちばん上の階層のindex.htmlです。ない場合は、ほかのHTML、Markdownの順に探します。</p>"),
    ("ボタンやグラフが動きません", "<p>画面下のモード切り替えで「インタラクティブ」を選んでください。信頼できるファイルにだけ使うことをおすすめします。</p><p>外部サイトへのリンクとフォームの送信は、どちらのモードでも動きません。サーバーとのやり取りを前提に作られたページも、正しく動かないことがあります。</p>"),
    ("リンクをタップしても開きません", "<p>外部サイトへの移動は、安全のためブロックしています。Markdownのリンクは、タップするとURLをコピーできるので、Safariに貼り付けて開いてください。ZIPの中のページどうしのリンクは、そのまま移動できます。</p>"),
    ("CSVの一部しか表示されません", "<p>表に出るのは先頭の500行です。モード切り替えで「生テキスト」を選ぶと、残りの行も読めます。</p>"),
    ("JSONの構造が表示されません", "<p>構文エラーがあると、該当する行と列を表示します。コメントや末尾のカンマが入ったJSONCには対応していません。2MBを超えるファイルは、ソースの一部だけを表示します。</p>"),
    ("PDFに書き出すには？", "<p>HTMLまたはMarkdownを開き、共有ボタンから「PDFを書き出す」を選びます。ページの読み込みが終わってから操作してください。「生テキスト」の表示中は書き出せません。動きのある部分は、PDFでは静止した状態になります。</p>"),
    ("取り込んだファイルを消すには？", "<p>一覧でファイルを左にスワイプすると削除できます。すべて消すときは、「設定」→「読み込んだファイルを消去」を選びます。消えるのはアプリの中のコピーで、「ファイル」などにある元のファイルは残ります。</p>"),
]


def support(faq):
    return f"""<h1>サポート</h1>
<p>iPhone・iPadアプリ「HTMLプレビュー」でファイルがうまく開けないときの対処と、お問い合わせ先です。</p>
<h2>困ったときは</h2>
{faq(SUPPORT)}
<h2>お問い合わせ</h2>
<p>解決しないときは、<a href="mailto:%EMAIL%">%EMAIL%</a>へお知らせください。次の内容があると調べやすくなります。</p>
<ul><li>アプリのバージョンと、iOSまたはiPadOSのバージョン</li><li>機種</li><li>ファイルの拡張子と、どのアプリから開いたか</li><li>選んでいた表示モードと、表示されたメッセージ</li></ul>
<p>個人情報や社外秘の内容を含むファイルは送らないでください。</p>
<p><a href="https://gist.github.com/Kaedeeeeeeeeee/394a005738e00a0f72bf9bd3a5abd59c">これまでのサポートページ（英語、GitHub）</a></p>"""


def privacy():
    return """<h1>プライバシーポリシー</h1>
<p class="date">最終更新：2026年12月29日（アプリのバージョン1.9.0に対応）</p>
<p>HTMLプレビューは、受け取ったファイルを端末の中で表示するアプリです。開発者はアプリを通じてデータを収集しません。</p>
<h2>収集しないもの</h2>
<p>アカウント登録、広告、利用状況の解析、追跡の仕組みはありません。ファイルの内容、ファイル名、使い方の記録を開発者に送信することもありません。</p>
<h2>端末に保存するもの</h2>
<ul><li>開いたファイルのコピーと、ZIPを展開した内容</li><li>貼り付けて作った文書</li><li>ファイルの表示名、固定、開いた日時、表示モード、読んでいた位置</li><li>文字サイズなどの表示設定</li><li>App Storeの評価をお願いする時期を決めるための、読んだ回数と日付</li></ul>
<p>これらはアプリ専用の領域に保存されます。iCloudなどで端末全体のバックアップを取っている場合は、バックアップに含まれることがあります。バックアップの設定はiOSで管理できます。</p>
<h2>HTMLファイルが行う通信</h2>
<p>新しく取り込んだHTMLは「インタラクティブ」モードで開きます。このモードでは、ページのJavaScriptが動き、インターネット上の画像やスクリプトなどを読み込みます。そのとき、接続先のサーバーにはIPアドレスなどが伝わります。ページのスクリプトが、そのページの内容や入力した内容を外部に送ることもあり得ます。これはHTMLファイル自体の動作で、開発者がデータを受け取ることはありません。</p>
<p>「安全プレビュー」に切り替えると、ページのJavaScriptを止め、インターネット上（HTTP・HTTPS）の素材をブロックします。外部ページへの移動とフォームの送信は、どちらのモードでもブロックします。</p>
<p>Markdownとして表示する文書では、インターネット上の画像を読み込みません。SVGの中のスクリプトや外部の素材も読み込みません。</p>
<h2>クリップボード</h2>
<p>クリップボードの内容は、貼り付けの操作をしたときにだけ読み取ります。自動では読み取りません。</p>
<h2>共有とPDF</h2>
<p>ファイルやPDFは、共有の操作をしたときにだけ、選んだアプリや相手に渡されます。</p>
<h2>削除</h2>
<p>一覧からファイルを削除すると、アプリの中のコピーが消えます。「設定」の「読み込んだファイルを消去」で、まとめて消すこともできます。アプリを削除すると、アプリの中のデータはすべて消えます。</p>
<h2>Appleが扱う情報</h2>
<p>購入やダウンロードはAppleが処理します。端末の設定で開発者との共有を許可している場合、Appleから匿名のクラッシュ情報や統計が開発者に提供されることがあります。</p>
<h2>お子様について</h2>
<p>このアプリは子ども向けに作られたものではなく、お子様のデータを収集することもありません。</p>
<h2>このサイトとお問い合わせ</h2>
<p>このサイトは、アクセス解析や広告を使っていません。配信にはGitHub Pagesを使っており、GitHubがIPアドレスなどのアクセス記録を扱うことがあります。</p>
<p>メールでお問い合わせいただいた場合、メールアドレスと内容は返信と対応のためだけに使います。連絡先：<a href="mailto:%EMAIL%">%EMAIL%</a></p>
<h2>変更</h2>
<p>内容を変えたときは、このページと最終更新日を更新します。</p>"""
