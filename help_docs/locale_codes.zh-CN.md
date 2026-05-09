<!-- SeleniumBase 文档 -->

<h2><a href="https://github.com/seleniumbase/SeleniumBase/"><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="32"></a> 语言区域代码</h2>

你可以指定一个语言区域代码（Language Locale Code），来定制受支持网站上的网页内容。使用 SeleniumBase，可以通过以下方式在命令行更改 Web 浏览器的语言区域：

```zsh
pytest --locale=CODE  # 例如：--locale=ru
```

在 ``SB()`` 和 ``Driver()`` 形式中，也可以这样设置 ``locale_code`` 参数：

```python
locale_code="CODE"  # 例如：SB(locale_code="en")
```

<h3><img src="https://seleniumbase.github.io/img/logo6.png" title="SeleniumBase" width="25"> 语言区域代码列表：</h3>

> 说明：下表中的 "Language"（语言）列保留英文名称（这些名称对应原始的 locale 标识），第三列为中文译名，方便参考；"Code"（代码）列为传给 ``--locale`` / ``locale_code`` 的实际 locale 代码，请保持原样使用。

<table>
    <thead><tr><th>Language</th><th>Code</th><th>中文</th></tr></thead>
    <tbody class="list">
      <tr><td>Afrikaans</td><td><code translate="no" dir="ltr">af</code></td><td>南非荷兰语</td></tr>
      <tr><td>Amharic</td><td><code translate="no" dir="ltr">am</code></td><td>阿姆哈拉语</td></tr>
      <tr><td>Arabic</td><td><code translate="no" dir="ltr">ar</code></td><td>阿拉伯语</td></tr>
      <tr><td>Arabic (Egypt)</td><td><code translate="no" dir="ltr">ar_<wbr>eg</code></td><td>阿拉伯语（埃及）</td></tr>
      <tr><td>Arabic (Saudi Arabia)</td><td><code translate="no" dir="ltr">ar_<wbr>sa</code></td><td>阿拉伯语（沙特阿拉伯）</td></tr>
      <tr><td>Basque</td><td><code translate="no" dir="ltr">eu</code></td><td>巴斯克语</td></tr>
      <tr><td>Belarusian</td><td><code translate="no" dir="ltr">be</code></td><td>白俄罗斯语</td></tr>
      <tr><td>Bengali</td><td><code translate="no" dir="ltr">bn</code></td><td>孟加拉语</td></tr>
      <tr><td>Bulgarian</td><td><code translate="no" dir="ltr">bg</code></td><td>保加利亚语</td></tr>
      <tr><td>Catalan</td><td><code translate="no" dir="ltr">ca</code></td><td>加泰罗尼亚语</td></tr>
      <tr><td>Chinese</td><td><code translate="no" dir="ltr">zh</code></td><td>中文</td></tr>
      <tr><td>Chinese (China Mainland)</td><td><code translate="no" dir="ltr">zh_<wbr>cn</code></td><td>中文（中国大陆）</td></tr>
      <tr><td>Chinese (Hong Kong)</td><td><code translate="no" dir="ltr">zh_<wbr>hk</code></td><td>中文（中国香港）</td></tr>
      <tr><td>Chinese (Taiwan)</td><td><code translate="no" dir="ltr">zh_<wbr>tw</code></td><td>中文（中国台湾）</td></tr>
      <tr><td>Croatian</td><td><code translate="no" dir="ltr">hr</code></td><td>克罗地亚语</td></tr>
      <tr><td>Czech</td><td><code translate="no" dir="ltr">cs</code></td><td>捷克语</td></tr>
      <tr><td>Danish</td><td><code translate="no" dir="ltr">da</code></td><td>丹麦语</td></tr>
      <tr><td>Dutch</td><td><code translate="no" dir="ltr">nl</code></td><td>荷兰语</td></tr>
      <tr><td>English</td><td><code translate="no" dir="ltr">en</code></td><td>英语</td></tr>
      <tr><td>English (United States)</td><td><code translate="no" dir="ltr">en_<wbr>us</code></td><td>英语（美国）</td></tr>
      <tr><td>English (Australia)</td><td><code translate="no" dir="ltr">en_<wbr>au</code></td><td>英语(澳大利亚)</td></tr>
      <tr><td>English (Canada)</td><td><code translate="no" dir="ltr">en_<wbr>ca</code></td><td>英语（加拿大）</td></tr>
      <tr><td>English (United Kingdom)</td><td><code translate="no" dir="ltr">en_<wbr>gb</code></td><td>英语（英国）</td></tr>
      <tr><td>English (Ireland)</td><td><code translate="no" dir="ltr">en_<wbr>ie</code></td><td>英语（爱尔兰）</td></tr>
      <tr><td>English (India)</td><td><code translate="no" dir="ltr">en_<wbr>in</code></td><td>英语（印度）</td></tr>
      <tr><td>English (Singapore)</td><td><code translate="no" dir="ltr">en_<wbr>sg</code></td><td>英语（新加坡）</td></tr>
      <tr><td>English (South Africa)</td><td><code translate="no" dir="ltr">en_<wbr>za</code></td><td>英语（南非）</td></tr>
      <tr><td>Estonian</td><td><code translate="no" dir="ltr">et</code></td><td>爱沙尼亚语</td></tr>
      <tr><td>Farsi</td><td><code translate="no" dir="ltr">fa</code></td><td>波斯语</td></tr>
      <tr><td>Filipino</td><td><code translate="no" dir="ltr">fil</code></td><td>菲律宾语</td></tr>
      <tr><td>Finnish</td><td><code translate="no" dir="ltr">fi</code></td><td>芬兰语</td></tr>
      <tr><td>French</td><td><code translate="no" dir="ltr">fr</code></td><td>法语</td></tr>
      <tr><td>French (Canada)</td><td><code translate="no" dir="ltr">fr_<wbr>ca</code></td><td>法语（加拿大）</td></tr>
      <tr><td>French (Switzerland)</td><td><code translate="no" dir="ltr">fr_<wbr>ch</code></td><td>法语（瑞士）</td></tr>
      <tr><td>Galician</td><td><code translate="no" dir="ltr">gl</code></td><td>加利西亚语</td></tr>
      <tr><td>German</td><td><code translate="no" dir="ltr">de</code></td><td>德语</td></tr>
      <tr><td>German (Austria)</td><td><code translate="no" dir="ltr">de_<wbr>at</code></td><td>德语（奥地利）</td></tr>
      <tr><td>Greek</td><td><code translate="no" dir="ltr">el</code></td><td>希腊语</td></tr>
      <tr><td>Gujarati</td><td><code translate="no" dir="ltr">gu</code></td><td>古吉拉特语</td></tr>
      <tr><td>Hebrew</td><td><code translate="no" dir="ltr">he</code></td><td>希伯来语</td></tr>
      <tr><td>Hindi</td><td><code translate="no" dir="ltr">hi</code></td><td>印地语</td></tr>
      <tr><td>Hungarian</td><td><code translate="no" dir="ltr">hu</code></td><td>匈牙利语</td></tr>
      <tr><td>Icelandic</td><td><code translate="no" dir="ltr">is</code></td><td>冰岛语</td></tr>
      <tr><td>Indonesian</td><td><code translate="no" dir="ltr">id</code></td><td>印度尼西亚语</td></tr>
      <tr><td>Italian</td><td><code translate="no" dir="ltr">it</code></td><td>意大利语</td></tr>
      <tr><td>Japanese</td><td><code translate="no" dir="ltr">ja</code></td><td>日语</td></tr>
      <tr><td>Kannada</td><td><code translate="no" dir="ltr">kn</code></td><td>卡纳达语</td></tr>
      <tr><td>Korean</td><td><code translate="no" dir="ltr">ko</code></td><td>韩语</td></tr>
      <tr><td>Lao</td><td><code translate="no" dir="ltr">lo</code></td><td>老挝语</td></tr>
      <tr><td>Latvian</td><td><code translate="no" dir="ltr">lv</code></td><td>拉脱维亚语</td></tr>
      <tr><td>Lingala</td><td><code translate="no" dir="ltr">ln</code></td><td>林加拉语</td></tr>
      <tr><td>Lithuanian</td><td><code translate="no" dir="ltr">lt</code></td><td>立陶宛语</td></tr>
      <tr><td>Malay</td><td><code translate="no" dir="ltr">ms</code></td><td>马来语</td></tr>
      <tr><td>Malayalam</td><td><code translate="no" dir="ltr">ml</code></td><td>马拉雅拉姆语</td></tr>
      <tr><td>Marathi</td><td><code translate="no" dir="ltr">mr</code></td><td>马拉地语</td></tr>
      <tr><td>Norwegian</td><td><code translate="no" dir="ltr">no</code></td><td>挪威语</td></tr>
      <tr><td>Polish</td><td><code translate="no" dir="ltr">pl</code></td><td>波兰语</td></tr>
      <tr><td>Portuguese</td><td><code translate="no" dir="ltr">pt</code></td><td>葡萄牙语</td></tr>
      <tr><td>Portuguese (Brazil)</td><td><code translate="no" dir="ltr">pt_<wbr>br</code></td><td>葡萄牙语（巴西）</td></tr>
      <tr><td>Portuguese (Portugal)</td><td><code translate="no" dir="ltr">pt_<wbr>pt</code></td><td>葡萄牙语（葡萄牙）</td></tr>
      <tr><td>Romanian</td><td><code translate="no" dir="ltr">ro</code></td><td>罗马尼亚语</td></tr>
      <tr><td>Russian</td><td><code translate="no" dir="ltr">ru</code></td><td>俄语</td></tr>
      <tr><td>Serbian</td><td><code translate="no" dir="ltr">sr</code></td><td>塞尔维亚语</td></tr>
      <tr><td>Slovak</td><td><code translate="no" dir="ltr">sk</code></td><td>斯洛伐克语</td></tr>
      <tr><td>Slovenian</td><td><code translate="no" dir="ltr">sl</code></td><td>斯洛文尼亚语</td></tr>
      <tr><td>Spanish</td><td><code translate="no" dir="ltr">es</code></td><td>西班牙语</td></tr>
      <tr><td>Spanish (Latin America)</td><td><code translate="no" dir="ltr">es_<wbr>419</code></td><td>西班牙语（拉丁美洲）</td></tr>
      <tr><td>Spanish (Argentina)</td><td><code translate="no" dir="ltr">es_<wbr>ar</code></td><td>西班牙语（阿根廷）</td></tr>
      <tr><td>Spanish (Chile)</td><td><code translate="no" dir="ltr">es_<wbr>cl</code></td><td>西班牙语（智利）</td></tr>
      <tr><td>Spanish (Colombia)</td><td><code translate="no" dir="ltr">es_<wbr>co</code></td><td>西班牙语（哥伦比亚）</td></tr>
      <tr><td>Spanish (Costa Rica)</td><td><code translate="no" dir="ltr">es_<wbr>cr</code></td><td>西班牙语（哥斯达黎加）</td></tr>
      <tr><td>Spanish (Dominican Rep.)</td><td><code translate="no" dir="ltr">es_<wbr>do</code></td><td>西班牙语（多米尼加共和国）</td></tr>
      <tr><td>Spanish (Ecuador)</td><td><code translate="no" dir="ltr">es_<wbr>ec</code></td><td>西班牙语（厄瓜多尔）</td></tr>
      <tr><td>Spanish (El Salvador)</td><td><code translate="no" dir="ltr">es_<wbr>sv</code></td><td>西班牙语（萨尔瓦多）</td></tr>
      <tr><td>Spanish (Guatemala)</td><td><code translate="no" dir="ltr">es_<wbr>gt</code></td><td>西班牙语（危地马拉）</td></tr>
      <tr><td>Spanish (Honduras)</td><td><code translate="no" dir="ltr">es_<wbr>hn</code></td><td>西班牙语（洪都拉斯）</td></tr>
      <tr><td>Spanish (Mexico)</td><td><code translate="no" dir="ltr">es_<wbr>mx</code></td><td>西班牙语（墨西哥）</td></tr>
      <tr><td>Spanish (Nicaragua)</td><td><code translate="no" dir="ltr">es_<wbr>ni</code></td><td>西班牙语（尼加拉瓜）</td></tr>
      <tr><td>Spanish (Panama)</td><td><code translate="no" dir="ltr">es_<wbr>pa</code></td><td>西班牙语（巴拿马）</td></tr>
      <tr><td>Spanish (Peru)</td><td><code translate="no" dir="ltr">es_<wbr>pe</code></td><td>西班牙语（秘鲁）</td></tr>
      <tr><td>Spanish (Puerto Rico)</td><td><code translate="no" dir="ltr">es_<wbr>pr</code></td><td>西班牙语（波多黎各）</td></tr>
      <tr><td>Spanish (Paraguay)</td><td><code translate="no" dir="ltr">es_<wbr>py</code></td><td>西班牙语（巴拉圭）</td></tr>
      <tr><td>Spanish (United States)</td><td><code translate="no" dir="ltr">es_<wbr>us</code></td><td>西班牙语（美国）</td></tr>
      <tr><td>Spanish (Uruguay)</td><td><code translate="no" dir="ltr">es_<wbr>uy</code></td><td>西班牙语（乌拉圭）</td></tr>
      <tr><td>Spanish (Venezuela)</td><td><code translate="no" dir="ltr">es_<wbr>ve</code></td><td>西班牙语（委内瑞拉）</td></tr>
      <tr><td>Swahili</td><td><code translate="no" dir="ltr">sw</code></td><td>斯瓦希里语</td></tr>
      <tr><td>Swedish</td><td><code translate="no" dir="ltr">sv</code></td><td>瑞典语</td></tr>
      <tr><td>Swiss German</td><td><code translate="no" dir="ltr">gsw</code></td><td>瑞士德语</td></tr>
      <tr><td>Tagalog</td><td><code translate="no" dir="ltr">tl</code></td><td>他加禄语</td></tr>
      <tr><td>Tamil</td><td><code translate="no" dir="ltr">ta</code></td><td>泰米尔语</td></tr>
      <tr><td>Telugu</td><td><code translate="no" dir="ltr">te</code></td><td>泰卢固语</td></tr>
      <tr><td>Thai</td><td><code translate="no" dir="ltr">th</code></td><td>泰语</td></tr>
      <tr><td>Turkish</td><td><code translate="no" dir="ltr">tr</code></td><td>土耳其语</td></tr>
      <tr><td>Ukrainian</td><td><code translate="no" dir="ltr">uk</code></td><td>乌克兰语</td></tr>
      <tr><td>Urdu</td><td><code translate="no" dir="ltr">ur</code></td><td>乌尔都语</td></tr>
      <tr><td>Vietnamese</td><td><code translate="no" dir="ltr">vi</code></td><td>越南语</td></tr>
      <tr><td>Zulu</td><td><code translate="no" dir="ltr">zu</code></td><td>祖鲁语</td></tr>
    </tbody>
  </table>
