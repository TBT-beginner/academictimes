# -*- coding: utf-8 -*-

ARTICLES = [ { 'category': 'law',
    'category_label': 'LAW & NATIONAL SECURITY • 入試長文頻出テーマ',
    'dialogue': [ { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'Keita先生、防空シールドのニュースを見ました！100億ポンドって日本円で2兆円近くですよね。空を守るシールドってSF映画みたいですけど、なんで今そんな巨額の予算が問題になってるんですか？'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '一番のショックはね、ウクライナ戦争などで分かった『数万円の安価な市販ドローン』に、従来の何億円もする巨大レーダーや高額ミサイルが太刀打ちできなくなってきたことなんだ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'えっ、何億円の迎撃ミサイルで何万円のドローンを落としてたら、一瞬で国のお金が底をついちゃいますね！'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'まさにそこなんだよ！だから網の目のように安価な迎撃システムを張り巡らせる必要がある。でも問題は、防衛省が『緊急事態だから議会の細かい審査を省いて一気に契約させてくれ』と求めていることなんだ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'なるほど！軍事の『スピード・秘密保持』と、民主主義の『国民の税金の使い道を議会が監視する責任（accountability）』が真っ向から衝突してるんですね。'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'その通り！東大や早稲田の法学部入試でも、単なる軍事ネタではなく『国家安全保障と民主主義・財政統制のジレンマ』として超頻出のテーマなんだよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'ニュースの表面だけでなく、法律や民主主義の根っこにある仕組みがすごくよく分かりました！'}],
    'factcheck': [ { 'body': '英政府が2025年後半から検討を進める統合防空ミサイル防衛（IAMD: Integrated Air and Missile '
                             'Defence）計画に基づく議論です。ウクライナ戦争における安価な徘徊型ドローン（FPV/Shahed型）の多用が、高額なパトリオット等の迎撃ミサイル運用の費用対効果に疑問を投げかけています。',
                     'title': '1. 計画の出所と防衛白書の文脈'},
                   { 'body': '100億ポンドという巨額支出に対し、英国会計検査院（National Audit '
                             'Office）は過去の防衛装備調達における度重なる予算超過と納期遅延を指摘。緊急調達特例を認めつつ、いかに議会統制を維持するかが最大の争点となっています。',
                     'title': '2. 法的・制度的課題：国会法と行政裁量'}],
    'faq': [ { 'a': "英国議会は二院制で、予算や法案の実質的決定権は民選の下院（House of Commons）にあります。長文では単に 'the Commons' や 'MPs（Members of "
                    "Parliament）' と略されることが多いため注意しましょう。",
               'q': 'House of Commons（下院）と House of Lords（上院）の入試での扱われ方は？'}],
    'headline_ja': '英国議会、100億ポンド規模の統合防空シールド計画を審議',
    'pronunciation': [ {'meaning': 'リンキング: 「デリバレイショノーヴァー」 [dɪˌlɪb.əˈreɪ.ʃən ˈoʊ.vər]', 'phrase': 'deliberation over'},
                       {'meaning': '第1音節を強く発音 [ˈɒb.sə.liːt]（オとソの弱化に注意）', 'phrase': 'obsolete のアクセント'}],
    'quiz': [ { 'correct_index': 0,
                'explanation': '【正解：A】<br>文中の render は make O C と同様に「OをC（の状態）にする」という第5文型（SVOC）の使役的用法です（conventional '
                               'radar networks が O、obsolete が C）。選択肢 A の <em>made his opinion clear</em> も同一の SVOC '
                               '構造（his opinion が O、clear が C）です。',
                'options': [ 'He made his opinion clear to the committee.',
                             'She gave a memorable performance on stage.',
                             'They translated the ancient document into English.',
                             'The court provided legal counsel for the defendant.'],
                'question': '文中の \'render\' と文法構造・意味が最も近い動詞の用法はどれですか。<br><em>"Defence analysts testify that the '
                            'unprecedented proliferation of low-cost autonomous drones has <strong>rendered</strong> '
                            'conventional radar networks largely obsolete."</em>'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br><code>balance A against B</code> '
                               'は「AとBを天秤にかける・比較衡量して調和させる」という法学・政策論述の最重要構文です。主権に基づく安全保障の要請（A）と、長年培われた公的説明責任の原則（B）の両立・均衡が求められていることを述べています。一方を完全に犠牲にするAやCは文意と矛盾します。',
                'options': [ '緊急資金の配分においては、国家の防衛権限の行使が議会の公的説明責任よりも常に優先されるべきである。',
                             '安全保障上の主権的特権を維持することと、国民に対する財政的説明責任を果たすことの双方の釣り合い（比較衡量）をとる必要がある。',
                             '従来の公的説明責任の原則を完全に破棄しなければ、迅速な主権防衛の資金を確保することは不可能である。',
                             '議会の法定監視を強めすぎると、国家主権に基づく緊急配分の正当性が法的に損なわれてしまう。'],
                'question': '文4の <em>"allocating emergency funds requires balancing sovereign security prerogatives '
                            'against long-standing principles of public accountability"</em> の論理的骨格として最も適切な解釈はどれですか。'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br>文3に <em>"ballooning fiscal commitments must not circumvent established '
                               'parliamentary '
                               'scrutiny"</em>（膨らみ続ける財政負担が確立された議会の精査を回避してはならない）と明記されており、Bが正解です。安価なドローンによって旧来のレーダー網が無力化（obsolete）されているため、Aは本文と真逆です。',
                'options': [ '安価なドローンの技術が不十分であり、従来のレーダー網の方が信頼性が高いため。',
                             '巨額に膨らむ財政負担が、確立された議会の厳格な法的監視手続きを骨抜き（回避）にすること。',
                             '欧州諸国との集団安全保障協定に違反して、英国独自の防衛網を単独で構築しようとしていること。',
                             '民間防衛企業への過度な補助金支出により、行政法上の透明性が完全に喪失していること。'],
                'question': '英国議会で100億ポンド規模の防空シールド計画に対して反対派議員が懸念を示している最大の論点は何ですか。'}],
    'related_links': [ { 'desc': '米軍戦略爆撃機のフェアフォード基地からの再配備。欧州防空網の実効性をめぐる安保条約上の論点。',
                         'relation': '【関連報道・続報】',
                         'title': 'US Bombers Relocated From RAF Fairford Amid Drone Alerts',
                         'url': '../../world/raf-fairford-bomber-redeployment/index.html'},
                       { 'desc': '公的警護権と防衛支出の法的前提。英国における公金支出と司法審査の法理。',
                         'relation': '【法制度の比較論考】',
                         'title': 'Judicial Review and Royal Security Funding',
                         'url': '../../law/royal-security-judicial-review/index.html'}],
    'sentences': [ { 'en': 'The British Parliament has commenced heated deliberation over a ten-billion-pound '
                           'procurement plan to construct a nationwide integrated air defence shield.',
                     'ja': '英国議会は、全国規模の統合防空シールドを構築するための100億ポンド規模の調達計画を巡り、白熱した審議を開始しました。'},
                   { 'en': 'Defence analysts testify that the unprecedented proliferation of low-cost autonomous '
                           'drones has rendered conventional radar networks largely obsolete.',
                     'ja': '防衛アナリストらは、安価な自律型ドローンの前例のない拡散により、従来のレーダー網の大部分が時代遅れ（無力化）になっていると証言しています。'},
                   { 'en': 'Opponents in the House of Commons demand strict statutory oversight, arguing that '
                           'ballooning fiscal commitments must not circumvent established parliamentary scrutiny.',
                     'ja': '下院の反対派は、膨らみ続ける財政負担が確立された議会の精査を回避（骨抜きに）してはならないと主張し、厳格な法定の監視を求めています。'},
                   { 'en': 'Constitutional scholars emphasize that allocating emergency funds requires balancing '
                           'sovereign security prerogatives against long-standing principles of public accountability.',
                     'ja': '憲法学者らは、緊急資金の配分には、国家主権に基づく安全保障上の特権と、長年培われてきた公的説明責任の諸原則との均衡が必要であると強調しています。'},
                   { 'en': 'Ultimately, the legislative outcome will determine how the United Kingdom reconciles rapid '
                           'deterrence modernization with statutory transparency in modern administrative law.',
                     'ja': '最終的に、この立法の行方は、英国が現代行政法において抑止力の迅速な近代化と法定の透明性をどのように調和させるかを決定づけることになります。'}],
    'slug': 'air-defence-shield',
    'source_attribution': '英The Times紙およびFinancial Timesの議会安保審議報道に基づき、大学入試・学術英語学習用に編集・解説したものです。',
    'source_name': 'The Times / Financial Times (2026年10月5日)',
    'source_url': 'https://www.thetimes.com/defence/uk-air-shield-debate-2026',
    'subhead': '急速に進化する無人機技術と欧州安保の再編。議会統制と防衛調達の透明性を法学英語で精読。',
    'syntax': [ { 'explanation': '文2の `rendered conventional radar networks largely obsolete` は、make O C '
                                 'よりも形式張った学術文・論説文の定番構文です。目的語Oが長い場合でも構造を見抜く力が問われます。',
                  'meaning': '第5文型（SVOC）の重要表現',
                  'phrase': 'render O C（OをCの状態にする）'},
                { 'explanation': '文4の `balancing sovereign security prerogatives against long-standing principles...` '
                                 'は、法学における「比例原則（Proportionality）」や「法益衡量」を英語で論じる際の必修表現です。',
                  'meaning': '法学・政策論述の最重要構文',
                  'phrase': 'balance A against B（AとBを天秤にかける・比較衡量する）'}],
    'title': 'British Parliament Debates £10bn Integrated Air Defence Shield',
    'vocab': [ { 'def': 'long and careful consideration or formal discussion.',
                 'ex': 'After hours of parliamentary deliberation, the amendment was passed.',
                 'meaning': '審議、熟考、慎重な検討',
                 'phonetic': '/dɪˌlɪb.əˈreɪ.ʃən/',
                 'pos': '名詞',
                 'word': 'deliberation'},
               { 'def': 'cause to be or become; make.',
                 'ex': 'The sudden power outage rendered the computerized control system useless.',
                 'meaning': '〜を（ある状態に）する（= make O C）',
                 'phonetic': '/ˈren.dər/',
                 'pos': '動詞',
                 'word': 'render'},
               { 'def': 'no longer produced or used; out of date.',
                 'ex': 'New satellite navigation systems have made paper nautical charts obsolete.',
                 'meaning': '時代遅れの、廃れた',
                 'phonetic': '/ˈɒb.sə.liːt/',
                 'pos': '形容詞',
                 'word': 'obsolete'},
               { 'def': 'find a way around an obstacle or rule.',
                 'ex': 'Corporations often hire tax specialists to circumvent strict financial regulations.',
                 'meaning': '（法や規制を）巧妙に回避する・迂回する',
                 'phonetic': '/ˌsɜː.kəmˈvent/',
                 'pos': '動詞',
                 'word': 'circumvent'},
               { 'def': 'restore friendly relations or make two conflicting ideas compatible.',
                 'ex': 'It is difficult to reconcile economic growth with ambitious carbon reduction goals.',
                 'meaning': '（二つの異なるものを）調和させる、和解させる',
                 'phonetic': '/ˈrek.ən.saɪl/',
                 'pos': '動詞',
                 'word': 'reconcile'}]},
  { 'category': 'science',
    'category_label': 'SCIENCE & MEDICINE • 入試長文頻出テーマ',
    'dialogue': [ { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'Keita先生、大腸がんって高齢者の病気だと思ってたんですが、50歳未満の若い世代で急増してるって本当ですか？私たち高校生や大学生にも関係あるんでしょうか…？'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '世界中の医学者が今、最大の危機感を持って調査しているんだよ。昔は遺伝的な要因が主だったんだけど、最近は家族にがん患者がいない20代や30代の患者が世界的に跳ね上がっているんだ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '怖いですね…記事を読むと『超加工食品』とか『マイクロプラスチック』が原因かもって書かれてました。'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'そう。コンビニのスナックや冷凍食品に含まれる乳化剤が、腸の内側を守る粘膜バリアを溶かしてしまい、微小なプラスチック粒子が血管に入り込んで慢性的な炎症を引き起こしているという仮説なんだ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '便利でおいしい加工食品が、知らないうちに私たちの腸内細菌のバランスを壊していたかもしれないんですね。'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '医学部や難関理系の入試では、単に『体に悪い』ではなく『人為的な食環境の変化が、細胞レベルの免疫やバリア機能にどう作用するか』という論理的因果関係を記述させる問題が急増しているんだよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '普段の食生活を見直すきっかけにもなりましたし、最新医学論文の因果関係の追い方がクリアに見えてきました！'}],
    'factcheck': [ { 'body': '米国がん協会（ACS）の2024-2026年レポートによると、1990年代以降に生まれた世代は、1950年頃に生まれた世代と比較して結腸がんリスクが2倍、直腸がんリスクが4倍に達しています。英国CRUK（Cancer '
                             'Research UK）も同様の傾向を報告しています。',
                     'title': '1. 統計的実証データ（米欧の疫学コホート）'},
                   { 'body': 'ハーバード大学T.H. '
                             'Chan公衆衛生大学院の研究では、乳化剤（emulsifiers）や人工甘味料を多く含む超加工食品が腸内粘膜バリアを菲薄化させ、毒素産生性大腸菌（pks+ E. '
                             'coli）のゲノム変異誘導を引き起こす経路が示唆されています。',
                     'title': '2. 病態生理学的メカニズムの研究仮説'}],
    'faq': [ { 'a': '極めて頻出です。腸内細菌叢だけでなく、皮膚や土壌の微生物生態系を指す語として、共通テスト・国公立二次・私大医歯薬・農学部などで出題例が激増しています。',
               'q': 'microbiome（マイクロバイオーム）は入試で頻出ですか？'}],
    'headline_ja': '50歳未満の大腸がん急増：腸内細菌と超加工食品を巡る最新医学研究',
    'pronunciation': [ {'meaning': '第4音節に第一アクセント [ˌkaʊn.tər.ɪnˈtʃuː.ɪ.tɪv]（「チュ」を強く）', 'phrase': 'counterintuitive'},
                       {'meaning': '第2音節を強く発音 [juːˈbɪk.wɪ.təs]（ユー・ビ・クウィタス）', 'phrase': 'ubiquitous'}],
    'quiz': [ { 'correct_index': 0,
                'explanation': '【正解：A】<br>ubiquitous は「至る所にある、広く行き渡った」という意味の学術形容詞で、同義語は A の pervasive（充満した、浸透した）です。C の '
                               'sporadic（散発的な、時々起こる）は反意語です。',
                'options': ['pervasive', 'nutritious', 'sporadic', 'confidential'],
                'question': '文中の \'ubiquitous\' と最も近い意味を持つ単語はどれですか。<br><em>"...hypothesize that the '
                            '<strong>ubiquitous</strong> consumption of ultra-processed foods disrupts the delicate '
                            'equilibrium..."</em>'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br>ここでの While '
                               'は時間を表すものではなく、「従来の知見（高齢者の細胞老化との相関）がある一方で、若年層の患者はそれとは異なり進行の速い末期腫瘍を呈している」という【事実の対比（contrast）】を表しています。大学入試の学術論説文で最も狙われる '
                               'While の用法です。',
                'options': [ '「〜している間に」（時間を表す従属接続詞）',
                             '「〜である一方で」（事実や学説の対比・譲歩を示す接続詞）',
                             '「〜である限りは」（条件・期間を表す接続詞）',
                             '「〜であるにもかかわらず」（原因・結果の因果関係を示す接続詞）'],
                'question': '文2 <em>"While historical data correlated gastrointestinal malignancies primarily with '
                            'cellular senescence, younger patients now present with biologically aggressive, '
                            'late-stage tumors."</em> における接続詞 <strong>While</strong> の用法・意味として最も適切なものはどれですか。'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br>文3に <em>"ultra-processed foods disrupts the delicate equilibrium of the '
                               'human gut microbiome"</em>（超加工食品による腸内細菌叢の破壊）、文4に <em>"chronic microplastic '
                               'accumulation induces persistent subclinical '
                               'inflammation"</em>（慢性的なマイクロプラスチック蓄積による潜在性炎症）が明記されています。',
                'options': [ '高齢化による免疫機能の自然低下と、遺伝子治療薬の副作用',
                             '超加工食品の日常的摂取による腸内細菌叢の乱れと、微小プラスチック蓄積による慢性的な潜在性炎症',
                             '運動不足による消化管運動の低下と、抗生物質の過剰処方によるアレルギー反応',
                             '早期検診政策の不備による発見遅れと、大気汚染物質の直接吸入'],
                'question': '若年層における大腸がん急増の要因として、本文中で臨床研究者や毒性学者から提起されている仮説の組み合わせとして最も適切なものはどれですか。'}],
    'related_links': [ { 'desc': '海洋生態系への熱・化学的ストレス。人為的環境汚染物質が細胞生体機能へ及ぼす影響の共通因子。',
                         'relation': '【環境・生体ストレス関連報道】',
                         'title': 'Mediterranean Marine Heatwaves Threaten Deep Corals',
                         'url': '../../science/mediterranean-marine-heatwaves/index.html'},
                       { 'desc': '若年期疾患の早期発見AIスクリーニングと、小児・未成年者の同意権をめぐる法医学的議論。',
                         'relation': '【先端医療・生命倫理の続報】',
                         'title': 'Algorithmic Diagnosis in Critical Care',
                         'url': '../../law/ai-pediatric-diagnosis-consent/index.html'}],
    'sentences': [ { 'en': 'Epidemiologists worldwide are confronting an alarming and counterintuitive trend: '
                           'colorectal cancer incidence among adults under fifty has climbed steadily over two '
                           'decades.',
                     'ja': '世界中の疫学者たちが、憂慮すべき直観に反する傾向に直面しています。それは、50歳未満の成人における大腸がんの発症率が過去20年間にわたり着実に上昇していることです。'},
                   { 'en': 'While historical data correlated gastrointestinal malignancies primarily with cellular '
                           'senescence, younger patients now present with biologically aggressive, late-stage tumors.',
                     'ja': '歴史的データは消化管の悪性腫瘍を主に細胞の老化と関連付けてきましたが、現在では若年患者が生物学的に進行の速い末期腫瘍を呈しています。'},
                   { 'en': 'Emerging clinical investigations hypothesize that the ubiquitous consumption of '
                           'ultra-processed foods disrupts the delicate equilibrium of the human gut microbiome.',
                     'ja': '最新の臨床研究は、超加工食品の遍在的（日常的）な摂取が、ヒトの腸内細菌叢（マイクロバイオーム）の繊細な平衡を破壊しているのではないかという仮説を立てています。'},
                   { 'en': 'Furthermore, toxicologists suggest that chronic microplastic accumulation induces '
                           'persistent subclinical inflammation within epithelial mucosal linings.',
                     'ja': 'さらに毒性学者らは、微小なマイクロプラスチックの慢性的な蓄積が、上皮粘膜組織の内側に持続的な潜在性炎症を引き起こしている可能性を指摘しています。'},
                   { 'en': 'Deciphering this complex oncological puzzle demands an interdisciplinary synthesis of '
                           'environmental toxicology, nutritional genomics, and proactive screening policies.',
                     'ja': 'この複雑な腫瘍学の謎を解明するには、環境毒性学、栄養ゲノム科学、そして積極的な早期検診政策の学際的な統合が求められています。'}],
    'slug': 'colorectal-cancer-under-50s',
    'source_attribution': '国際医学誌Nature Medicineおよび英BBC Healthの調査報道に基づき、大学入試・学術英語学習用に編集・解説したものです。',
    'source_name': 'Nature Medicine / BBC Health (2026年10月4日)',
    'source_url': 'https://www.nature.com/articles/s41591-026-cancer-under50',
    'subhead': '若年層で急増するがん罹患率の謎。科学誌Natureが警告する現代の食環境、マイクロプラスチックと生体変容。',
    'syntax': [ { 'explanation': '文2の `While historical data correlated A with B, younger patients now present '
                                 'with...` のように、過去の知見と現在の新事実を対比させる構文は読解・要約問題で主眼（メインアイデア）を見抜く鍵になります。',
                  'meaning': '新旧の学説・対立事実を際立たせる譲歩・対比構文',
                  'phrase': "While S V ..., S' V'...（〜である一方で、対比のWhile）"},
                { 'explanation': '科学論文では「因果関係（cause and effect）」と「相関関係（correlation）」を明確に区別して論述します。correlate '
                                 'は入試自由英作文でも重宝する動詞です。',
                  'meaning': '因果関係・相関関係を論じる医学英語の骨格',
                  'phrase': 'correlate A with B（AをBと関連付ける・相関させる）'}],
    'title': 'The Unsolved Surge: Colorectal Cancer Rates Among Under-50s',
    'vocab': [ { 'def': 'contrary to intuition or to common-sense expectation.',
                 'ex': 'It may seem counterintuitive, but exercising when tired can actually boost energy levels.',
                 'meaning': '直観に反する、常識とは逆の',
                 'phonetic': '/ˌkaʊn.tər.ɪnˈtʃuː.ɪ.tɪv/',
                 'pos': '形容詞',
                 'word': 'counterintuitive'},
               { 'def': 'the state or presence of a malignant, life-threatening tumor.',
                 'ex': 'Early biopsy is vital to confirm whether the tissue exhibits malignancy.',
                 'meaning': '悪性腫瘍、悪性度',
                 'phonetic': '/məˈlɪɡ.nən.si/',
                 'pos': '名詞',
                 'word': 'malignancy'},
               { 'def': 'present, appearing, or found everywhere.',
                 'ex': 'Smartphones have become ubiquitous in modern metropolitan life.',
                 'meaning': '至る所にある、遍在する',
                 'phonetic': '/juːˈbɪk.wɪ.təs/',
                 'pos': '形容詞',
                 'word': 'ubiquitous'},
               { 'def': 'a localized physical condition in which part of the body becomes reddened, swollen, and '
                        'painful.',
                 'ex': 'Chronic inflammation is widely recognized as a trigger for various cardiovascular disorders.',
                 'meaning': '炎症',
                 'phonetic': '/ˌɪn.fləˈmeɪ.ʃən/',
                 'pos': '名詞',
                 'word': 'inflammation'},
               { 'def': 'relating to more than one branch of knowledge.',
                 'ex': 'Climate change research requires an interdisciplinary collaboration between meteorologists and '
                       'economists.',
                 'meaning': '学際的な、複数の学問分野にまたがる',
                 'phonetic': '/ˌɪn.təˌdɪs.ɪˈplɪn.ər.i/',
                 'pos': '形容詞',
                 'word': 'interdisciplinary'}]},
  { 'category': 'world',
    'category_label': 'WORLD & SECURITY • 入試長文頻出テーマ',
    'dialogue': [ { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'アメリカ軍の巨大な爆撃機B-52が、イギリスの有名なフェアフォード基地から突然移動したって記事がありました。これって基地が閉鎖されちゃうってことですか？'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '閉鎖ではないんだけど、軍事戦略の大転換なんだ。フェアフォード基地の周辺で不審な民間ドローンが何度も目撃されて、どこに巨大爆撃機が駐留しているかがリアルタイムで敵に筒抜けになってしまったんだよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '現代のドローンって、スマホや市販カメラで軍事基地の中まで偵察できちゃうんですね…！'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'そうなんだ。昔なら巨大な基地に兵力を集めておくのが最強だったけれど、今は『一箇所に集めているとドローンや精密ミサイルで一網打尽にされる』時代になった。だから兵力をヨーロッパ中の小さな基地に分散させる戦略をとっているんだ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'なるほど！軍事同盟（NATO）の中で、一つの基地に頼るのではなくネットワーク全体で生き残りを図るわけですね。'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '素晴らしい理解だね！入試の国際政治長文でも『集中から分散へ』という近代軍事ドクトリンの変容は、慶應や東大の現代社会・英語で非常に狙われやすい視点だよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'ニュースの1行から、現代の戦争や安全保障の根本的なゲームチェンジが見えてきて面白いです！'}],
    'factcheck': [ { 'body': 'イングランド南部グロスターシャーに所在する英空軍フェアフォード基地は、欧州で唯一の米空軍重爆撃機（B-52H, B-1B, '
                             'B-2）常設運用能力を持つ前方作戦基地（FOB）です。冷戦期からコソボ紛争、イラク戦争に至るまで中東・東欧任務の重要結節点として機能してきました。',
                     'title': '1. RAFフェアフォード基地の戦略的地位'},
                   { 'body': '米国防総省が推進するACE（機敏な戦闘配備）構想に基づき、単一の巨大空軍基地に全機を集積させず、複数の小型分散拠点へ数機単位で機動展開することで、弾道ミサイルや小型ドローン群による一括破壊リスクを極小化する運用原則が採られています。',
                     'title': '2. 分散作戦ドクトリン（Agile Combat Employment）'}],
    'faq': [ { 'a': '大学入試では政治的党派色（どちらかの国を一方的に非難・礼賛する言説）は排除されます。代わりに「国際法の枠組み（Visiting Forces Act, '
                    'treaties）」「戦略理論（deterrence, vulnerability）」「外交交渉の語彙」が客観的学術英語として出題されます。',
               'q': '入試英語で軍事・戦争関連のテーマを扱う際の注意点は？'}],
    'headline_ja': '米戦略爆撃機、ドローン警戒を受け英フェアフォード基地から再配備',
    'pronunciation': [ {'meaning': '第2音節を強く発音 [dɪˈter.əns]（テを強調）', 'phrase': 'deterrence のアクセント'},
                       {'meaning': '母音「g」は発音せず「ソヴリン」 [ˈsɒv.rɪn]', 'phrase': 'sovereign'}],
    'quiz': [ { 'correct_index': 1,
                'explanation': '【正解：B】<br>文4に <em>"intended not to signal retreat, but rather to reinforce deterrence '
                               'by denying adversaries an easy preemptive strike"</em> '
                               'と明記されており、B（敵による先制攻撃を阻止し、確実な防衛的抑止力を維持すること）が正解です。',
                'options': [ 'To permanently dismantle long-range bomber capabilities in Europe.',
                             'To avoid preemptive attacks and maintain credible defensive deterrence.',
                             'To protest against the bilateral Visiting Forces Act framework.',
                             'To cut military expenditure during peacetime operations.'],
                'question': "文脈上、米欧州軍による 'dispersal doctrines（兵力分散ドクトリン）' "
                            'が実施された真の目的として最も適切なものはどれですか。<br><em>"Strategic scholars observe that dispersal doctrines '
                            'are intended not to signal retreat, but rather to reinforce deterrence by denying '
                            'adversaries an easy preemptive strike."</em>'},
              { 'correct_index': 0,
                'explanation': '【正解：A】<br>delineate '
                               'は「（境界線や規則を）明確に画定する、輪郭をはっきり描く」という意味の学術語彙です。文脈上、英国内に駐留する米軍資産が「厳密に画定された法的枠組みの中で」運用されていることを示しており、A（clearly '
                               'defined）が同義です。',
                'options': ['clearly defined', 'randomly chosen', 'repeatedly abolished', 'financially supported'],
                'question': '文3の <em>"foreign military assets stationed on sovereign British soil operate within a '
                            'tightly <strong>delineated</strong> framework of mutual jurisdictional consent."</em> '
                            'における <strong>delineated</strong> と最も意味が近いものはどれですか。'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br><code>not A, but rather B</code> '
                               'は「AではなくむしろBである」という対比構文です。世間や敵対者が「爆撃機の移動＝英欧からの撤退・弱腰」と受け取る可能性（A）を明確に退け、「先制攻撃を阻止して抑止力を盤石にするための再配置（B）」であることを論理的に際立たせています。',
                'options': [ '敵に対する全面的な降伏を偽装して、相手を奇襲するための欺瞞工作を表している。',
                             '「Aではなく、むしろBである」という対比構造（not A, but rather B）を用い、世間の誤解（撤退）を否定して真の軍事的意図（抑止力の強化）を強調している。',
                             '過去の作戦方針と現在の作戦方針が完全に一致していることを証明する同格構文である。',
                             '条件節の if が省略された仮定法過去完了の倒置構文である。'],
                'question': '文4の構文 <em>"are intended not to signal retreat, but rather to reinforce '
                            'deterrence..."</em> に関する文法・論理の説明として最も適切なものはどれですか。'}],
    'related_links': [ { 'desc': '英本土の防空シールド計画。基地防衛と低空ドローン脅威に対する技術的・法的対抗措置。',
                         'relation': '【先行報道・政策的背景】',
                         'title': 'British Parliament Debates £10bn Air Defence Shield',
                         'url': '../../law/air-defence-shield/index.html'},
                       { 'desc': '軍事基地と地方農村地帯の土地利用、航空規制を巡る地域社会の現実。',
                         'relation': '【英国社会・地域経済論】',
                         'title': 'Jeremy Clarkson on British Enterprise',
                         'url': '../../society/clarkson-business-red-tape/index.html'}],
    'sentences': [ { 'en': 'United States European Command has confirmed the temporary redeployment of B-52 strategic '
                           'bombers from RAF Fairford to more dispersed subterranean staging facilities.',
                     'ja': '米欧州軍は、英空軍フェアフォード基地から、より分散配置された地下前進基地施設へのB-52戦略爆撃機の即時的な一時再配備を確認しました。'},
                   { 'en': 'Military liaisons stated that recent anomalous unmanned aerial incursions near NATO '
                           'perimeters necessitated an immediate re-evaluation of base vulnerability.',
                     'ja': '軍事連絡官らは、NATO周辺境界付近での最近の変則的な無人航空機による領空侵入を受け、基地の脆弱性に関する即時の再評価が必要になったと述べました。'},
                   { 'en': 'Under the bilateral Visiting Forces Act, foreign military assets stationed on sovereign '
                           'British soil operate within a tightly delineated framework of mutual jurisdictional '
                           'consent.',
                     'ja': '二国間訪問軍協定（Visiting Forces Act）に基づき、主権を有する英国領土に駐留する外国軍事資産は、厳密に画定された相互管轄合意の枠組みの中で運用されています。'},
                   { 'en': 'Strategic scholars observe that dispersal doctrines are intended not to signal retreat, '
                           'but rather to reinforce deterrence by denying adversaries an easy preemptive strike.',
                     'ja': '戦略研究者らは、兵力分散ドクトリンは撤退の合図ではなく、敵対者による容易な先制攻撃を阻止（拒否）することによって抑止力を強化することを意図していると指摘しています。'},
                   { 'en': 'This operational adjustment underscores how modern asynchronous warfare continually '
                           'reshapes the geopolitical calculus of collective self-defence treaties.',
                     'ja': 'この作戦上の調整は、現代の非同期型（非対称）戦争が集団的自衛権条約の地政学的力学（計算）をいかに絶え間なく再形成しているかを浮き彫りにしています。'}],
    'slug': 'raf-fairford-bomber-redeployment',
    'source_attribution': 'ロイター通信およびAP通信の欧州軍事動向電に基づき、大学入試・学術英語学習用に編集・解説したものです。',
    'source_name': 'Reuters / AP News (2026年10月6日)',
    'source_url': 'https://www.reuters.com/world/europe/us-bombers-fairford-redeployment-2026',
    'subhead': '政治的偏向を排し、国際法・安保条約上の兵力再配置（redeployment）と抑止理論（deterrence）を検証。',
    'syntax': [ { 'explanation': '文4の `intended not to signal retreat, but rather to reinforce deterrence...` '
                                 'は、一般的な思い込み（A＝撤退）を否定し、本質的な軍事・政策的意図（B＝抑止力の強化）を強調する黄金パターンです。下線部和訳やパラグラフ要約で最重要視されます。',
                  'meaning': '誤解を否定し真の意図を提示する論説の骨格構文',
                  'phrase': 'not A, but rather B（Aではなく、むしろBである）'},
                { 'explanation': '文4後半の `by denying adversaries an easy preemptive strike` における by -ing '
                                 'は、「いかにして抑止力を成立させるか」の具体的ロジックを提示しています。deny A B（AからBの機会を奪う）の語法と連動しています。',
                  'meaning': '抑止・防衛メカニズムを具体的に説明する表現',
                  'phrase': 'by -ing（〜することによって：手段・方法）'}],
    'title': 'Strategic Realignment: US Bombers Relocated From RAF Fairford Amid Drone Alerts',
    'vocab': [ { 'def': 'the movement of troops, equipment, or resources to a new location or task.',
                 'ex': 'The rapid redeployment of patrol vessels restored stability along the contested maritime '
                       'border.',
                 'meaning': '再配備、兵力再配置',
                 'phonetic': '/ˌriː.dɪˈplɔɪ.mənt/',
                 'pos': '名詞',
                 'word': 'redeployment'},
               { 'def': 'the quality or state of being exposed to the possibility of being attacked or harmed.',
                 'ex': 'Cybersecurity audits revealed critical vulnerabilities in the municipal hospital database.',
                 'meaning': '脆弱性、弱点',
                 'phonetic': '/ˌvʌl.nər.əˈbɪl.ə.ti/',
                 'pos': '名詞',
                 'word': 'vulnerability'},
               { 'def': 'describe or portray something precisely; indicate the exact position of a border.',
                 'ex': 'The bilateral treaty clearly delineated the exclusive economic zones of both nations.',
                 'meaning': '厳密に画定する、輪郭を描く',
                 'phonetic': '/dɪˈlɪn.i.eɪt/',
                 'pos': '動詞',
                 'word': 'delineate'},
               { 'def': 'the action of discouraging an action or event through instilling doubt or fear of the '
                        'consequences.',
                 'ex': 'Effective nuclear deterrence relies heavily on credible second-strike capability.',
                 'meaning': '抑止、抑止力',
                 'phonetic': '/dɪˈter.əns/',
                 'pos': '名詞',
                 'word': 'deterrence'},
               { 'def': 'serving or intended to forestall something, especially to prevent an anticipated hostile '
                        'action.',
                 'ex': 'The prime minister authorized a preemptive strike to disable imminent ballistic threats.',
                 'meaning': '先制の、機先を制する',
                 'phonetic': '/priˈemp.tɪv/',
                 'pos': '形容詞',
                 'word': 'preemptive'}]},
  { 'category': 'society',
    'category_label': 'SOCIETY & PSYCHOLOGY • 入試長文頻出テーマ',
    'dialogue': [ { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '通学電車で知らない人に軽く会釈したり、カフェの店員さんに『ごちそうさま』と一言声をかけるだけで、孤独感が消えて幸せになれる…というシカゴ大学の実験ですね！'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'そう！シカゴ大のEpley教授の研究なんだけど、みんな『他人に話しかけたら迷惑がられるに決まってる』と過小評価しているんだ。でも実際に話しかけてみると、話しかけられた側もすごく嬉しい気持ちになるんだよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '確かに！朝のコンビニで店員さんが笑顔で一言添えてくれるだけで、その日一日いい気分で過ごせたりしますもんね。'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'その微小なつながりを社会学では『弱い紐帯（Weak '
                            'Ties）』と呼ぶんだ。親友や家族のような濃密な関係だけじゃなく、街ですれ違う人との緩いつながりこそが、大都市のストレスから心を守るクッションになるんだね。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'イヤホンをして外界を遮断する現代人の孤立（Culture欄の記事）と表裏一体のテーマですね！'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '見事な連想力！入試の自由英作文で『現代の都市生活におけるウェルビーイングとは何か』を書くときの強力な論拠になるよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'ちょっとした笑顔や挨拶一つで街全体の空気が変わると思うと、明日から実践したくなりますね！'}],
    'factcheck': [ { 'body': "Nicholas Epley & Juliana Schroeder (2014) による研究 'Mistakenly Seeking Solitude'（Journal of "
                             'Experimental Social '
                             'Psychology）。シカゴの通勤列車・バスで乗客に見知らぬ人と会話させた実験により、事前の「不快になるだろう」という予想に反して有意に幸福度が向上することが実証されました。',
                     'title': '1. シカゴ大学 Nicholas Epley 教授の研究論文'},
                   { 'body': 'BBCとマンチェスター大学が共同実施した55,000人規模の調査でも、16〜24歳の若年層の40%が頻繁に孤独を感じており、見知らぬ他者とのささやかな挨拶（micro-interaction）が孤独感を即時緩和する効果が確認されています。',
                     'title': '2. 英国BBCの Loneliness Experiment 調査'}],
    'faq': [ { 'a': '家族や親友のような強い結びつき（strong ties）は似た情報しか共有されませんが、近所の店員やすれ違う知人のような浅い関係（weak '
                    'ties）こそが、未知の情報や新たな機会をもたらし、社会全体の孤立を防ぐという社会学の金字塔理論です。',
               'q': 'Mark Granovetter の『弱い紐帯の強み』とは何ですか？'}],
    'headline_ja': '都市の脆きセレンディピティ：なぜ大都会は見知らぬ他者との微小な触れ合いに飢えているのか',
    'pronunciation': [ {'meaning': '第3音節を強く発音 [ˌser.ənˈdɪp.ə.ti]（ディを強調）', 'phrase': 'serendipity'},
                       {'meaning': '第3音節に主アクセント [ˌplʊə.rəˈlɪs.tɪk]（リスを強調）', 'phrase': 'pluralistic'}],
    'quiz': [ { 'correct_index': 1,
                'explanation': '【正解：B】<br>文3の <em>"a cognitive paradox wherein mutual desire for connection is masked '
                               'by outward indifference"</em> '
                               'から、B（他者が無関心だと思い込むあまり、自身もつながりたいという欲求を外面的な無関心で覆い隠してしまう状況）が正解です。',
                'options': [ 'A mental state where passengers refuse to use modern navigation systems.',
                             'A situation where individuals hide their wish to connect because they assume others do '
                             'not care.',
                             'A lack of education among urban citizens regarding public transportation rules.',
                             'An economic gap resulting from insufficient municipal investments.'],
                'question': '文中の \'pluralistic ignorance（多元的無知）\' の定義として最も合致するものはどれですか。<br><em>"Sociologists attribute '
                            'this chronic reluctance to pluralistic ignorance, a cognitive paradox wherein mutual '
                            'desire for connection is masked by outward indifference."</em>'},
              { 'correct_index': 0,
                'explanation': '【正解：A】<br><code>attribute A to B</code> '
                               'は「A（結果・状態）をB（原因・理由）に帰する」「Aの原因はBにあると考える」という入試最頻出の因果関係構文です。ここでは「他人に話しかけようとしない慢性的ためらい（A）」の根本原因が「多元的無知（B）」にあると論じています。因果の向きを取り違えないことが極めて重要です。',
                'options': [ '見知らぬ他者に話しかけるのをためらう原因は、「多元的無知」という心理現象にあると考えている。',
                             '「多元的無知」を解決するためには、他者へのためらいを完全に排除しなければならないと主張している。',
                             '多元的無知という結果が生じたのは、人々が日常的に他者と積極的に対話したからだと結論づけている。',
                             '他者とのつながりを求める欲求が、社会学研究の慢性的停滞を引き起こしていると批判している。'],
                'question': '文3 <em>"Sociologists attribute this chronic reluctance to pluralistic ignorance..."</em> '
                            'における動詞句 <strong>attribute A to B</strong> の解釈として最も適切なものはどれですか。'},
              { 'correct_index': 2,
                'explanation': '【正解：C】<br>文5にある <code>antidote to the pervasive loneliness '
                               'epidemic</code>（孤独の蔓延に対する解毒剤・対抗手段）に基づいた問題です。antidote は「解毒剤、解決策」の意味。Aの '
                               'deterrent（抑止力）、Bの catalyst（触媒・促進要因）、Dの obstacle（障害物）は文脈に合いません。',
                'options': ['deterrent', 'catalyst', 'antidote', 'obstacle'],
                'question': '空所に当てはまる語として文脈上最も適切なものを選択してください。<br><em>"Researchers found that brief, casual '
                            'interactions with store clerks and train conductors act as a powerful ( '
                            '&nbsp;&nbsp;&nbsp;&nbsp; ) to urban loneliness."</em>'}],
    'related_links': [ { 'desc': 'TIME誌巻頭エッセイ。イヤホンを外すことで取り戻す日常の思考の余白（reverie）と都市の温もり。',
                         'relation': '【本論考の姉妹編・応用実践】',
                         'title': 'The Case Against Wearing Headphones in Public',
                         'url': '../../culture/headphones-in-public/index.html'},
                       { 'desc': '過密な大都市と地方農村における共同体意識、社会的孤立の構造的差異。',
                         'relation': '【都市と地方コミュニティの比較】',
                         'title': 'Jeremy Clarkson on British Enterprise',
                         'url': '../../society/clarkson-business-red-tape/index.html'}],
    'sentences': [ { 'en': 'In contemporary metropolitan sociology, researchers increasingly lament the systematic '
                           'erosion of spontaneous micro-interactions among daily urban commuters.',
                     'ja': '現代の都市社会学において、研究者たちは日々の都市通勤者の間で偶発的な微小な触れ合いが組織的に衰退していることをますます嘆いています。'},
                   { 'en': 'Behavioural experiments demonstrate that while individuals mistakenly anticipate '
                           'awkwardness when initiating brief dialogues with strangers, actual encounters yield '
                           'profound emotional well-being.',
                     'ja': '行動科学の実験は、見知らぬ他者と短い対話を始めるときに人々が不器用さや気まずさを誤って予期する一方で、実際の出会いは深い感情的幸福をもたらすことを実証しています。'},
                   { 'en': 'Sociologists attribute this chronic reluctance to pluralistic ignorance, a cognitive '
                           'paradox wherein mutual desire for connection is masked by outward indifference.',
                     'ja': '社会学者らは、この慢性的ためらいを「多元的無知」に帰しています。これは、互いにつながりたいという欲求が、外面的な無関心によって覆い隠されてしまう認知的逆説です。'},
                   { 'en': "Mark Granovetter's celebrated sociological thesis on the strength of weak ties suggests "
                           'that fleeting acquaintances foster crucial social resilience across diverse communities.',
                     'ja': 'マーク・グラノヴェッターの著名な社会学理論「弱い紐帯の強み」は、束の間の知人関係が多様なコミュニティ全体に不可欠な社会的強靭さ（レジリエンス）を育むことを示唆しています。'},
                   { 'en': 'Re-establishing incidental civil engagement in communal transit spaces may therefore serve '
                           'as a vital antidote to the pervasive loneliness epidemic of our modern era.',
                     'ja': 'したがって、公共交通空間における偶発的で市民的な関わりを再構築することは、現代の蔓延する孤独の流行病に対する極めて重要な解毒剤として機能する可能性があります。'}],
    'slug': 'psychology-casual-encounters',
    'source_attribution': '環境心理学の最新学術論文およびBBC Futureの特集報道に基づき、大学入試・学術英語学習用に編集・解説したものです。',
    'source_name': 'Journal of Environmental Psychology / BBC Future (2026年10月5日)',
    'source_url': 'https://www.sciencedirect.com/journal/journal-of-environmental-psychology/2026/micro-encounters',
    'subhead': '大都市の孤独と社会心理学。TIME誌イヤホン問題の科学的根拠となったシカゴ大学Epley教授の通勤実験を深掘り精読。',
    'syntax': [ { 'explanation': '文3の `Sociologists attribute this chronic reluctance to pluralistic ignorance...` '
                                 'は、事象Aの原因として理論Bを同定する定番学術表現です。attribute A to B ＝ ascribe A to B ＝ owe A to B '
                                 'のパラフレーズが入試で狙われます。',
                  'meaning': '社会科学論文における最重要の因果関係構文',
                  'phrase': 'attribute A to B（AをBに帰する、Aの原因はBにあると考える）'},
                { 'explanation': '文3の `a cognitive paradox wherein mutual desire for connection is masked...` は、先行詞 '
                                 'paradox の中身を具体的に説明する格調高い関係副詞です。in which と同義ですが、論説文特有の厳密さを醸し出します。',
                  'meaning': '学術的定義を導く格式高い関係詞',
                  'phrase': 'wherein（その中で、それにおいて：関係副詞）'}],
    'title': 'The Fragile Serendipity: Why Megacities Starve for Everyday Micro-Interactions',
    'vocab': [ { 'def': 'the occurrence and development of events by chance in a happy or beneficial way.',
                 'ex': 'Finding her future business partner on a delayed train was a pure stroke of serendipity.',
                 'meaning': '思わぬ幸運、偶発的な素晴らしい発見',
                 'phonetic': '/ˌser.ənˈdɪp.ə.ti/',
                 'pos': '名詞',
                 'word': 'serendipity'},
               { 'def': 'unwillingness or disinclination to do something.',
                 'ex': 'Despite his initial reluctance, he agreed to address the international assembly.',
                 'meaning': '気が進まないこと、ためらい',
                 'phonetic': '/rɪˈlʌk.təns/',
                 'pos': '名詞',
                 'word': 'reluctance'},
               { 'def': 'a seemingly absurd or contradictory statement or proposition which when investigated may '
                        'prove to be well founded.',
                 'ex': 'The paradox of hyper-connectivity is that digital networking often deepens subjective '
                       'loneliness.',
                 'meaning': '逆説、パラドックス',
                 'phonetic': '/ˈpær.ə.dɒks/',
                 'pos': '名詞',
                 'word': 'paradox'},
               { 'def': 'the capacity to withstand or to recover quickly from difficulties; toughness.',
                 'ex': 'Community garden projects enhance urban psychological resilience during economic crises.',
                 'meaning': '回復力、強靭性、レジリエンス',
                 'phonetic': '/rɪˈzɪl.jəns/',
                 'pos': '名詞',
                 'word': 'resilience'},
               { 'def': 'a medicine taken or given to counteract a particular poison; something that counteracts an '
                        'unpleasant feeling or situation.',
                 'ex': 'Daily intellectual curiosity is often the best antidote to intellectual stagnation.',
                 'meaning': '解毒剤、解決策',
                 'phonetic': '/ˈæn.ti.dəʊt/',
                 'pos': '名詞',
                 'word': 'antidote'}]},
  { 'category': 'culture',
    'category_label': 'CULTURE & OBITUARY • 入試長文頻出テーマ',
    'dialogue': [ { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '世界中で3億部も本を売ったベストセラー作家のジェフリー・アーチャーさんが亡くなったんですね。でも記事を読むと、政治家でスキャンダルがあって刑務所にも入っていたとか…すごい波乱万丈な人生ですね！'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'まさに彼自身が書いた小説以上にドラマチックな生涯だったんだ。『ケインとアベル』などの大ヒット作を生み出しながら、偽証罪で服役。でも獄中でも日記を書いて、それもベストセラーにして復活したんだよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '失敗してもただでは起きないバイタリティが凄まじいです！イギリスの人たちは、なぜ彼をそこまで愛し、同時に厳しく批判したんでしょうか？'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'イギリス社会の『特権階級の道徳的責任』への厳しさと、大衆が求めた『圧倒的に面白いストーリーテリングの力』の二面性だね。高級文学とは違う、ページをめくる手が止まらない物語の魔力を持っていたんだ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '大学入試の英語でも、偉人の評伝（Obituary）は慶應や早稲田の文学部・法学部でよく出題されますよね。'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'その通り！単なる賛美ではなく、長所と短所、社会的評価の揺れ動きを客観的に記述する文体を味わうには最高の題材だよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '『ケインとアベル』、日本語版でも英語版でも一度読んでみたくなりました！'}],
    'factcheck': [ { 'body': '1940年生まれ。オックスフォード大学で学び、29歳で庶民院議員に当選。1974年の詐欺被害による破産危機を機に執筆した『百万ドルをとり返せ（Not a Penny More, '
                             'Not a Penny Less）』で作家デビュー。『カインとアベル（Kane and Abel）』は世界中で大ベストセラーを記録しました。',
                     'title': '1. アーチャー氏の波乱の生涯'},
                   { 'body': '1987年の名誉毀損裁判における偽証罪（perjury）に問われ、2001年に懲役4年の実刑判決を受けて服役。獄中での日記『獄中記（A Prison '
                             'Diary）』3部作を出版し、英国の刑務所環境の改善を訴える論客としても注目されました。',
                     'title': '2. 司法裁判と受刑体験'}],
    'faq': [ { 'a': '故人の生涯を通じて一時代の政治・文化・思想が凝縮されており、多様な時制（過去完了、完了分詞構文）や豊かな修辞（metaphor, irony）を試すのに最適な題材だからです。',
               'q': 'Obituary（追悼記事・評伝）が入試に出る理由は？'}],
    'headline_ja': 'ジェフリー・アーチャー氏死去（86歳）：英ベストセラー界を制覇した波乱万丈のストーリーテラー',
    'pronunciation': [ {'meaning': '第1音節を強く発音 [ˈpɪə.ləs]（ピアリス）', 'phrase': 'peerless'},
                       {'meaning': '第1音節を強く発音 [ˈpɜː.dʒər.i]（パージャリ）', 'phrase': 'perjury'}],
    'quiz': [ { 'correct_index': 0,
                'explanation': '【正解：A】<br>concede は「（しぶしぶ事実を）認める、承認する」という意味で、同義語は A の acknowledge です。Bの fabricate '
                               'は「捏造する」、Cの diminish は「縮小する」、Dの prosecute は「起訴する」です。',
                'options': ['acknowledged', 'fabricated', 'diminished', 'prosecuted'],
                'question': '文中の \'conceded\' と最も近い意味の動詞はどれですか。<br><em>"Literary critics who once dismissed his prose '
                            'as formulaic melodrama eventually <strong>conceded</strong> that his mastery of '
                            'unputdownable narrative suspense remained fundamentally unsurpassed."</em>'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br><code>Having + 過去分詞</code> '
                               'は完了分詞構文で、主節の時制（demonstrated）よりも前の過去の出来事・経験を表します。ここでは「破産と服役という底知れぬ挫折を経験し、それを乗り越えた上で、驚くべき復活の力を発揮した」という時間の前後関係と背景を格調高く示しています。',
                'options': [ '破産と服役を「回避するために」、復活の能力を発揮した（目的）。',
                             '深刻な経済的破綻と服役という逆境を「経験したにもかかわらず（乗り越えた上で）」、劇的な復活を遂げた（先行する事実・譲歩的背景）。',
                             'もし破綻や服役を「経験していなかったならば」、決して作家として成功しなかっただろう（仮定法過去完了）。',
                             '経済的成功を収めながら「同時に」、刑務所での服役を開始した（同時進行）。'],
                'question': '文2 <em>"Having weathered acute financial ruin and subsequent imprisonment for perjury, '
                            'Archer demonstrated an astonishing capacity for personal and professional '
                            'resurrection."</em> の文頭にある完了分詞構文 <strong>Having weathered</strong> '
                            'が表す意味・論理関係として最も適切なものはどれですか。'},
              { 'correct_index': 2,
                'explanation': '【正解：C】<br>文3に <em>"Literary critics who once dismissed his prose as formulaic '
                               'melodrama eventually conceded that his mastery of unputdownable narrative suspense '
                               'remained fundamentally unsurpassed."</em> '
                               'とあり、かつて型通りのメロドラマと見限っていた批評家たちも、本を置かせないサスペンス構成の卓越性を認めざるを得なくなったと記述されています。',
                'options': [ '当初から純文学の巨匠として激賞されていたが、晩年はマンネリ化を酷評された。',
                             '初期の政治小説のみが高く評価され、その後の家族大河小説は完全に無視された。',
                             '当初は型通りの陳腐なメロドラマと見なされていたが、やがて読者を引き込む圧倒的なサスペンス描写の手腕が認められた。',
                             '偽証罪での服役以降、文芸批評界から永久に追放され、商業的にも大失敗した。'],
                'question': 'ジェフリー・アーチャー氏の作家活動に対する批評家たちの評価の変遷として、本文の記述と合致するものはどれですか。'}],
    'related_links': [ { 'desc': 'デジタル音声消費の時代における活字文化と白昼夢（reverie）の価値。',
                         'relation': '【文化・読書論の関連報道】',
                         'title': 'The Case Against Wearing Headphones in Public',
                         'url': '../../culture/headphones-in-public/index.html'},
                       { 'desc': '英国法曹界と刑務所改革、名誉毀損裁判（libel trial）の法学的変遷。',
                         'relation': '【英国法と司法制度論】',
                         'title': 'Judicial Review and Royal Security Funding',
                         'url': '../../law/royal-security-judicial-review/index.html'}],
    'sentences': [ { 'en': 'Jeffrey Archer, the peerless British novelist whose sensational career spanned high-stakes '
                           'politics, judicial controversy, and phenomenal literary triumphs, has died at eighty-six.',
                     'ja': '緊迫した政治の表舞台、司法を揺るがす論争、そして驚異的な文学的成功にまたがる波乱万丈のキャリアを送った無類の英国小説家、ジェフリー・アーチャー氏が86歳で死去しました。'},
                   { 'en': 'Having weathered acute financial ruin and subsequent imprisonment for perjury, Archer '
                           'demonstrated an astonishing capacity for personal and professional resurrection.',
                     'ja': '壊滅的な財政的破綻と、その後の偽証罪による服役という逆境を乗り越え、アーチャー氏は驚くべき人間的・職業的な復活の力を示しました。'},
                   { 'en': 'Literary critics who once dismissed his prose as formulaic melodrama eventually conceded '
                           'that his mastery of unputdownable narrative suspense remained fundamentally unsurpassed.',
                     'ja': 'かつて彼の文章を型通りのメロドラマと一蹴した文芸批評家たちも、本を置かせない物語サスペンスにおける彼の卓越した手腕が本質的に類を見ないものであったことをやがて認めました。'},
                   { 'en': 'With over three hundred million copies sold internationally, his intricate family sagas '
                           'illuminated the relentless ambition and moral ambiguities of late-twentieth-century '
                           'Britain.',
                     'ja': '全世界で3億部以上を売り上げた彼の綿密な家族大河小説群は、20世紀後半の英国における冷徹な野心と道徳的曖昧さを鮮やかに照らし出しました。'},
                   { 'en': 'His passing marks the closure of a turbulent chapter in popular publishing, leaving behind '
                           'a testament to the enduring human thirst for gripping narrative craft.',
                     'ja': '彼の逝去は大衆出版における激動の時代の終焉を告げるとともに、心を掴む物語技巧に対する人間の不変の渇望への証拠を後世に残しています。'}],
    'slug': 'jeffrey-archer-obituary',
    'source_attribution': '英The Guardian紙およびThe Timesの追悼評伝報道に基づき、大学入試・学術英語学習用に編集・解説したものです。',
    'source_name': 'The Guardian / The Times (2026年10月5日)',
    'source_url': 'https://www.theguardian.com/books/2026/oct/05/jeffrey-archer-obituary',
    'subhead': '全世界3億部超の物語作家。政界追放、服役、そして不屈の文学的再起を評伝英語で読み解く。',
    'syntax': [ { 'explanation': '文2の Having weathered acute financial ruin and subsequent imprisonment, Archer '
                                 'demonstrated... は、主節の時制（過去）よりもさらに前の出来事を表す完了分詞構文です。大学入試の文法・整序・和訳の超頻出項目です。',
                  'meaning': '主節の動作に先行する過去の経験・原因を示す構文',
                  'phrase': 'Having p.p. ..., S V（完了分詞構文）'},
                { 'explanation': '文3の critics who once dismissed... eventually conceded that... '
                                 'は、当初の批判的立場から最終的な客観評価へ移行する際の定番構文です。',
                  'meaning': '議論の転換・譲歩を示す論述重要動詞',
                  'phrase': 'concede that S V（〜であることを認める）'}],
    'title': 'Jeffrey Archer: The Flamboyant Storyteller Who Conquered British Bestsellers Dies at 86',
    'vocab': [ { 'def': 'unequalled; unrivaled; matchless.',
                 'ex': 'Her peerless dedication to social reform inspired generations of activists.',
                 'meaning': '比類のない、無双の',
                 'phonetic': '/ˈpɪə.ləs/',
                 'pos': '形容詞',
                 'word': 'peerless'},
               { 'def': 'the offense of willfully telling an untruth in a court after having taken an oath.',
                 'ex': 'The witness was indicted for perjury after contradictory video evidence emerged.',
                 'meaning': '偽証罪、宣誓後の偽証',
                 'phonetic': '/ˈpɜː.dʒər.i/',
                 'pos': '名詞',
                 'word': 'perjury'},
               { 'def': 'the revitalization or revival of something that was inactive, disused, or decayed.',
                 'ex': 'The economic resurrection of the industrial harbor astonished regional planners.',
                 'meaning': '復活、再生、復興',
                 'phonetic': '/ˌrez.ərˈek.ʃən/',
                 'pos': '名詞',
                 'word': 'resurrection'},
               { 'def': 'produced in accordance with a slavishly followed rule or style; predictable.',
                 'ex': 'Critics panned the summer blockbuster for its predictable, formulaic plot.',
                 'meaning': '型通りの、決まり文句の',
                 'phonetic': '/ˌfɔː.mjəˈleɪ.ɪk/',
                 'pos': '形容詞',
                 'word': 'formulaic'},
               { 'def': 'something that serves as tangible proof or evidence of a fact or quality.',
                 'ex': 'The cathedral stands as an enduring testament to medieval engineering brilliance.',
                 'meaning': '証拠、誓約、証し',
                 'phonetic': '/ˈtes.tə.mənt/',
                 'pos': '名詞',
                 'word': 'testament'}]},
  { 'category': 'law',
    'category_label': 'LAW & CONSTITUTION • 入試長文頻出テーマ',
    'dialogue': [ { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '英国王室を離脱したヘンリー王子が『イギリスに帰国したときの警察の公的警護を復活させてほしい』と訴えている裁判で、チャールズ国王が裁判費用を出さないと決めたという記事ですね。家族の問題のようにも見えますが…'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '一見ゴシップに見えるけれど、本質は『公金（税金）の配分と行政の裁量権』という行政法の超重要テーマなんだよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '王族であっても、公務を辞めた人に国の税金でSPをつけるべきかどうか、という問題ですね？'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'そう。警護を決める公的委員会が『一般人と同じリスク評価に基づいて判断する』としたことに対し、王子側は『判断が不当だ（行政裁量の逸脱）』と司法審査を求めた。でも国王は『法と平等の原則』を尊重して口出ししない姿勢を示したんだ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '『王族であっても法の下の平等（Rule of Law）に従うべきだ』という英国憲政の歴史的な精神が働いているんですね！'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'その通り！東大や早稲田の入試長文で頻出する『公金の使途と行政裁量の限界』を理解する上で、これ以上ない生きた教材だよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'ニュースの裏にある『民主主義と法の支配』の重みがすごく腑に落ちました！'}],
    'factcheck': [ { 'body': '王室および公人警護執行委員会（Royal and VIP Executive Committee: RAVEC）は、内務省、ロンドン警視庁（Metropolitan '
                             'Police）、王室職員の代表で構成され、情報機関（MI5）の脅威評価に基づき公費警護レベルを決定します。',
                     'title': '1. RAVECの組織と権限'},
                   { 'body': '2020年に公務から退いたヘンリー王子が訪英時の警察警護削減を不当として内務省を訴えた一連の司法審査請求が背景にあります。自費での警察警護雇用要求も治安部隊の私兵化につながるとして却下されています。',
                     'title': '2. ヘンリー王子（サセックス公爵）の訴訟経緯'}],
    'faq': [ { 'a': '行政府や公的機関の決定・処分が、法的な権限内で行われたか（ultra viresでないか）、公正な手続きに従ったか、極端に不合理（Wednesbury '
                    'unreasonableness）でないかを高等法院が審査する制度です。',
               'q': '英国における Judicial Review（司法審査）とは？'}],
    'headline_ja': '君主と国家：王室警護費の撤回と司法審査（Judicial Review）を巡る憲法論争',
    'pronunciation': [ {'meaning': '「ファイナイト」 [ˈfaɪ.naɪt]（フィニットではない点に注意）', 'phrase': 'finite の発音'},
                       {'meaning': '第2音節を強く発音 [dɪˈskreʃ.ən]（スクレを強調）', 'phrase': 'discretion'}],
    'quiz': [ { 'correct_index': 0,
                'explanation': '【正解：A】<br>finite は「有限の、限られた」という意味なので、反意語は A の boundless（無限の、果てしない）です。B の scarce '
                               'は「乏しい、不足した」で類義語です。',
                'options': ['boundless', 'scarce', 'statutory', 'arbitrary'],
                'question': '文中の \'finite\' と反意語の関係にある単語はどれですか。<br><em>"...when apportioning <strong>finite</strong> '
                            'taxpayer resources for domestic counter-terrorism operations."</em>'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br><code>where A ends and B begins</code> '
                               'は「どこでAが終わり、Bが始まるか（二者の境界線・分水嶺）」を示す重要構文です。王族としての特権（constitutional '
                               'privilege）と、すべての国民に公費が平等に扱われるべきという公法の支配（egalitarian rule of public '
                               'law）の境界線を高等法院が判例として画定することを指しています。',
                'options': [ '王室のメンバーには英国憲法上、いかなる場合も一般市民以上の恒久的特権が保障されるべきであるという主張。',
                             '司法審査を通じて、王族であっても法の下の平等の原則に従うべきか、あるいは伝統的特権が優先されるべきかという境界線を確定すること。',
                             '警察組織に対する民間警護会社の優位性を法律によって明確に確立すること。',
                             '国王個人が司法府の決定をいつでも無効化できる新たな大権を制定すること。'],
                'question': '文末の <em>"The eventual High Court precedent will critically delineate where constitutional '
                            'privilege ends and the egalitarian rule of public law begins."</em> '
                            'の意図する憲法上の論点として最も適切なものはどれですか。'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br>文4に <em>"Crown attorneys insist that the executive branch must retain '
                               'unhindered flexibility when apportioning finite taxpayer resources for domestic '
                               'counter-terrorism operations."</em> '
                               'と明記されています。納税者の有限な資源を対テロ作戦に配分する際、行政に柔軟な裁量（flexibility）が必要であるという主張が根拠です。',
                'options': [ '王室メンバーが自ら警護を辞退し、民間警備会社との専属契約を希望したため。',
                             '国内の対テロ作戦において、限られた納税者の資金を配分するための自由で柔軟な行政裁量を保持する必要があるため。',
                             '過去の判例により、王位継承順位の低い王族には一切の公的警護が禁止されているため。',
                             '警察官の不足により、ロンドン市外での武装警護が物理的に不可能になったため。'],
                'question': '内務省・政府側（Crown attorneys）が、警護体制の縮小・見直しを正当化するために主張している根拠は何ですか。'}],
    'related_links': [ { 'desc': '国家安全保障上の巨額支出に対する議会統制と司法判断の境界線。',
                         'relation': '【防衛・警護支出の関連報道】',
                         'title': 'British Parliament Debates £10bn Air Defence Shield',
                         'url': '../../law/air-defence-shield/index.html'},
                       { 'desc': '王室・富裕層の税制優遇措置と近代民主主義における公平負担原則。',
                         'relation': '【公金と世襲財産の法的論考】',
                         'title': 'Inheritance Tax at the Crossroads',
                         'url': '../../society/inheritance-tax-reform-debate/index.html'}],
    'sentences': [ { 'en': 'Buckingham Palace has formally clarified that King Charles III will not subsidize private '
                           'legal challenges initiated against the Home Office regarding armed security provision.',
                     'ja': 'バッキンガム宮殿は、武装警護の提供をめぐり内務省に対して提起された私的な異議申し立て（訴訟）に対し、チャールズ国王が財政的援助を行わない方針を公式に明らかにしました。'},
                   { 'en': 'At the heart of the dispute is RAVEC, the statutory committee tasked with assessing '
                           'dynamic threat levels to determine which royal figures qualify for publicly funded '
                           'protection.',
                     'ja': 'この紛争の核心にあるのはRAVEC（王族・要人警護評価委員会）であり、どの王族が公費による警護の対象となるかを決定するために動的な脅威水準を査定する法定機関です。'},
                   { 'en': 'Claimants argue that downgrading protective details constitutes an unreasonable exercise '
                           'of administrative discretion under modern standards of judicial review.',
                     'ja': '原告側は、警護態勢の格下げは現代の司法審査基準に照らして行政裁量の不合理な行使に当たると主張しています。'},
                   { 'en': 'Conversely, Crown attorneys insist that the executive branch must retain unhindered '
                           'flexibility when apportioning finite taxpayer resources for domestic counter-terrorism '
                           'operations.',
                     'ja': 'これに対し政府側弁護団は、国内の対テロ作戦において有限な納税者の資源を配分する際、行政部門には阻害されない柔軟性が保持されなければならないと主張しています。'},
                   { 'en': 'The eventual High Court precedent will critically delineate where constitutional privilege '
                           'ends and the egalitarian rule of public law begins.',
                     'ja': '最終的な高等法院の判例は、憲法上の特権がどこで終わり、平等主義的な公法の支配がどこから始まるのかを決定的に画定することになります。'}],
    'slug': 'royal-security-judicial-review',
    'source_attribution': '英The Daily Telegraph紙およびBBC Newsの法廷報道に基づき、大学入試・学術英語学習用に編集・解説したものです。',
    'source_name': 'The Daily Telegraph / BBC News (2026年10月5日)',
    'source_url': 'https://www.telegraph.co.uk/royal-family/2026/security-judicial-review-ruling',
    'subhead': '公金支出の限界と国家の安全保障義務。英国憲法慣習法における行政裁量の司法統制を精読。',
    'syntax': [ { 'explanation': '文2の the statutory committee tasked with assessing dynamic threat levels... '
                                 'は、主格の関係代名詞節（which is tasked with...）の簡略形で、公的文書や法律英語で極めて多用されます。',
                  'meaning': '行政機関や委員会の法的権限・役割を簡潔に説明する表現',
                  'phrase': 'tasked with -ing（〜する任務を課された：過去分詞の後置修飾）'},
                { 'explanation': '文5の delineate where constitutional privilege ends and the egalitarian rule of public '
                                 'law begins は、対比される二概念の境界（demarcation line）を詩的かつ厳密に論じる表現です。',
                  'meaning': '二つの概念の境界線を画定する格調高い修辞',
                  'phrase': 'where A ends and B begins（どこでAが終わり、Bが始まるか）'}],
    'title': 'The Sovereign and the State: Judicial Review and Royal Security Funding',
    'vocab': [ { 'def': 'support an organization or activity financially.',
                 'ex': 'The local municipality subsidizes public transit fares for elderly residents.',
                 'meaning': '補助金を支給する、財政的に援助する',
                 'phonetic': '/ˈsʌb.sɪ.daɪz/',
                 'pos': '動詞',
                 'word': 'subsidize'},
               { 'def': 'the freedom to decide what should be done in a particular situation.',
                 'ex': 'Judges exercise wide discretion when determining appropriate probation periods.',
                 'meaning': '裁量権、自由裁量、慎重さ',
                 'phonetic': '/dɪˈskreʃ.ən/',
                 'pos': '名詞',
                 'word': 'discretion'},
               { 'def': 'divide up and share out.',
                 'ex': 'Parliament voted to apportion additional relief funds to drought-stricken regions.',
                 'meaning': '配分する、割り当てる',
                 'phonetic': '/əˈpɔː.ʃən/',
                 'pos': '動詞',
                 'word': 'apportion'},
               { 'def': 'having limits or bounds; not infinite.',
                 'ex': 'Earth possesses finite reserves of rare mineral resources.',
                 'meaning': '有限の、限定された',
                 'phonetic': '/ˈfaɪ.naɪt/',
                 'pos': '形容詞',
                 'word': 'finite'},
               { 'def': 'believing in or based on the principle that all people are equal and deserve equal rights and '
                        'opportunities.',
                 'ex': 'The judicial system rests upon the egalitarian ideal that all citizens stand equal before the '
                       'law.',
                 'meaning': '平等主義の、万人平等の',
                 'phonetic': '/ɪˌɡæl.ɪˈteə.ri.ən/',
                 'pos': '形容詞',
                 'word': 'egalitarian'}]},
  { 'category': 'society',
    'category_label': 'SOCIETY & ECONOMICS • 入試長文頻出テーマ',
    'dialogue': [ { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '元トップギアの司会者ジェレミー・クラークソンさんが『イギリスで新しく店や事業を始める奴なんているわけがない』と毒舌を吐いているコラム、めちゃくちゃ痛快でした！何に怒っているんですか？'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '彼は農場で採れた農産物を売るレストランや売店を開こうとしたんだけど、地元の協議会から『駐車場の舗装が景観を乱す』『看板の文字が大きすぎる』と何十回も申請を却下されたんだ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '田舎を盛り上げようとしているのに、細かいお役所のルール（Red Tape）に邪魔されまくったんですね。'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'そう。イギリスでは若者や起業家が新しいビジネスを立ち上げようとしても、古い規制や許認可の手続きに数年と数千万円が奪われて挫折してしまうケースが多発しているんだ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'でも、無制限に許可を出すと環境破壊や騒音問題が起きるから、規制側にも守るべき理由はあるんですよね？'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'その通り！『景観や自然の保全』と『地域経済の活性化・雇用創出』のせめぎ合いだね。クラークソン特有の皮肉（Irony）の背後にある、先進国共通の閉塞感を読むのがポイントだよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '皮肉たっぷりの英語表現を楽しみながら、地方創生と規制緩和のリアルな難しさが学べました！'}],
    'factcheck': [ { 'body': '英オックスフォードシャー州チャドリンントンにあるクラークソン氏の農場。直売所やレストラン開設を巡り、地元ウエスト・オックスフォードシャー地区評議会（WODC）との間で計画許可（planning '
                             'permission）をめぐる激しい対立が勃発し、全国的な法制度論争に発展しました。',
                     'title': '1. ディドリー・スクワット農場（Diddly Squat Farm）騒動'},
                   { 'body': '自然景観の保全（AONB: Area of Outstanding Natural '
                             'Beauty）を名目に、農業施設内での直売や加工品販売が過度に制限され、EU離脱後の直接補助金削減に苦しむ農家の自活を阻害していると全国農民連合（NFU）も是正を求めています。',
                     'title': '2. 英国農村計画法（Town and Country Planning Act）の矛盾'}],
    'faq': [ { 'a': 'Orwellian（ジョージ・オーウェルの『1984』に由来する監視社会的な）、Homeric（ホメロス的な英雄的スケールの）、Machiavellian（マキャベリ的な権謀術数の）などと並び、難関大入試の教養語彙として頻出します。',
               'q': 'Kafkaesque（カフカ的）のような文学由来の形容詞は入試に出ますか？'}],
    'headline_ja': 'ジェレミー・クラークソン、英産業論を語る：地方起業を蝕む官僚主義と規制の重圧',
    'pronunciation': [ {'meaning': '第2音節を強く発音 [ɪˈnɔː.ɡjə.reɪt]（ノーを強調）', 'phrase': 'inaugurate'},
                       {'meaning': '第2音節を強く発音 [kəˈnʌn.drəm]（ナンを強調）', 'phrase': 'conundrum'}],
    'quiz': [ { 'correct_index': 2,
                'explanation': '【正解：C】<br>文脈上、sclerosis '
                               'は本来「硬化症」を意味しますが、ここでは官僚主義的な規則の硬直化・融通の利かなさを指しており、C（柔軟性を欠き、事業を息苦しくさせる官僚的規制）が正解です。',
                'options': [ 'Physical damage to public railway tracks.',
                             'A medical disease affecting agricultural cattle.',
                             'Inflexible and suffocating bureaucratic regulations.',
                             'A successful tax incentive for new farm shops.'],
                'question': '文中の \'regulatory sclerosis\' が指す状態として最も適切なものはどれですか。<br><em>"...noting that '
                            '<strong>regulatory sclerosis</strong> disproportionately penalizes agile rural '
                            'cooperatives..."</em>'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br><code>queries why any rational entrepreneur would...</code> '
                               'は修辞的疑問（反語）のニュアンスを含んでおり、「合理的な起業家が今の英国で会社や農場を立ち上げようとするだろうか、いや誰もしない（するわけがない）」という、官僚主義と規制だらけの英国経済に対する辛辣な批判を表現しています。',
                'options': [ '現代の英国には起業を志す優秀な若者が極めて多く存在していることを賞賛している。',
                             '「まともな思考力がある起業家なら、今の英国で新規開業などするはずがない」という、過酷な規制環境に対する痛烈な反語的批判。',
                             '農業分野における起業家に対して、政府が多額の起業準備金を支給している事実を紹介している。',
                             'どのような事業計画が最も銀行融資を受けやすいかを行政に問い合わせている。'],
                'question': '文1 <em>"broadcaster Jeremy Clarkson queries why any rational entrepreneur would '
                            'inaugurate a new enterprise in contemporary Britain."</em> '
                            'における修辞の意図（含意）として最も適切なものはどれですか。'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br>文5に <em>"the perennial macroeconomic conundrum between preserving pristine '
                               'countryside environments and fostering grassroots commercial '
                               'competitiveness"</em>（手つかずの田園環境を保護することと、草の根の商業的競争力を育むこととの間の永遠のマクロ経済的難題）と明記されています。',
                'options': [ '外国からの安価な農産物輸入を禁止すべきか、自由貿易協定を推進すべきかという対立。',
                             '美しい手つかずの自然環境を景観保全することと、草の根の起業家精神や商業競争力を育てることの両立の難しさ。',
                             '都市部への人口集中を是正するために、地方の農民に重税を課すべきか否かという議論。',
                             'テレビ番組のロケ地としての観光収入と、地元住民の静穏な生活環境をめぐる対立。'],
                'question': '記事で指摘されている、英国の地方経済が直面している「マクロ経済的難題（perennial macroeconomic conundrum）」とはどのようなものですか。'}],
    'related_links': [ { 'desc': '農業用資産の優遇見直しと家族経営ビジネスの将来を巡る財政論争。',
                         'relation': '【英国税制・事業承継の続報】',
                         'title': 'Inheritance Tax at the Crossroads',
                         'url': '../../society/inheritance-tax-reform-debate/index.html'},
                       { 'desc': '都市の孤立と農村コミュニティにおける対人関係、地域資本の構造。',
                         'relation': '【地方と大都市の比較社会学】',
                         'title': 'The Fragile Serendipity',
                         'url': '../../society/psychology-casual-encounters/index.html'}],
    'sentences': [ { 'en': 'In a characteristically provocative essay for The Sunday Times, broadcaster Jeremy '
                           'Clarkson queries why any rational entrepreneur would inaugurate a new enterprise in '
                           'contemporary Britain.',
                     'ja': 'サンデー・タイムズ紙に寄せた極めて刺激的な論説の中で、司会者のジェレミー・クラークソン氏は、現代の英国で新たな事業を立ち上げようとする理性的な起業家など果たしているのだろうかと問いかけています。'},
                   { 'en': 'Drawing from his turbulent tenure managing Diddly Squat Farm, he excoriates local planning '
                           'authorities for stifling agricultural diversification under layers of Kafkaesque '
                           'bureaucracy.',
                     'ja': 'ディドリー・スクワット農場を経営した自身の波乱に満ちた経験を引き合いに出し、カフカ的な官僚主義の重層の下で農業の多角化を押し潰している地方都市計画当局を激しく糾弾しています。'},
                   { 'en': 'Economists corroborate his anecdotal lament, noting that regulatory sclerosis '
                           'disproportionately penalizes agile rural cooperatives attempting to insulate themselves '
                           'against erratic harvest yields.',
                     'ja': '経済学者たちも彼の個人的な嘆きを裏付けており、規制の硬直化（動脈硬化）が、不安定な農作物収穫から身を守ろうと試みる機敏な農村協同組合に不釣り合いな打撃を与えていると指摘しています。'},
                   { 'en': 'Unless municipal councils abandon procedural obstructionism in favor of pragmatic '
                           'commercial vitality, Britain risks extinguishing the entrepreneurial spirit underpinning '
                           'regional economies.',
                     'ja': '地方自治体が手続き偏重のサボタージュ（妨害工作）を捨てて実践的な商業の活力に舵を切らない限り、英国は地域経済を支える起業家精神を根絶させてしまう危険があります。'},
                   { 'en': 'The controversy highlights the perennial macroeconomic conundrum between preserving '
                           'pristine countryside environments and fostering grassroots commercial competitiveness.',
                     'ja': 'この論争は、手つかずの田園環境を保護することと、草の根の商業的競争力を育むこととの間の、永遠のマクロ経済学的難題（ジレンマ）を鮮明に浮き彫りにしています。'}],
    'slug': 'clarkson-business-red-tape',
    'source_attribution': '英The Sunday Times紙の論説コラムに基づき、大学入試・学術英語学習用に編集・解説したものです。',
    'source_name': 'The Sunday Times (2026年10月4日)',
    'source_url': 'https://www.thetimes.co.uk/comment/jeremy-clarkson-rural-business-red-tape',
    'subhead': '人気農場経営から見えた英国経済の閉塞感。規制緩和、地方創生、反語表現（Rhetoric）を入試英語で精読。',
    'syntax': [ { 'explanation': '文1の queries why any rational entrepreneur would inaugurate a new enterprise... '
                                 'は、「まともな起業家なら誰も始めない」という筆者の強い確信を読者に問いかける反語です。内容一致問題で肯定と誤認しないよう注意が必要です。',
                  'meaning': '強烈な否定と批判を含意する修辞的疑問',
                  'phrase': 'queries why any S would V（いかなるSがVしようとするだろうか：反語構文）'},
                { 'explanation': '文4の Unless municipal councils abandon procedural obstructionism..., Britain risks '
                                 'extinguishing... は、論説文の結論部で抜本的改革を読者や政府に迫る際の典型的な論理パターンです。',
                  'meaning': '緊急の政策転換を促す条件警告構文',
                  'phrase': "Unless S V, S' risks -ing（〜しない限り、S'は〜する危険がある）"}],
    'title': 'Jeremy Clarkson on British Enterprise: The Crippling Weight of Rural Regulation',
    'vocab': [ { 'def': 'begin or introduce a system, policy, or period.',
                 'ex': 'The university inaugurated a brand-new research center for renewable materials.',
                 'meaning': '（事業・時代を）開始する、就任させる',
                 'phonetic': '/ɪˈnɔː.ɡjə.reɪt/',
                 'pos': '動詞',
                 'word': 'inaugurate'},
               { 'def': 'censure or criticize severely.',
                 'ex': 'The parliamentary report excoriated the defense ministry for procurement delays.',
                 'meaning': '厳しく非難する、酷評する',
                 'phonetic': '/ɪkˈskɔː.ri.eɪt/',
                 'pos': '動詞',
                 'word': 'excoriate'},
               { 'def': 'excessive resistance to change; rigid stagnation.',
                 'ex': 'Institutional sclerosis has prevented the bureau from adopting digital cloud tools.',
                 'meaning': '硬化症、（組織・制度の）硬直化',
                 'phonetic': '/skləˈrəʊ.sɪs/',
                 'pos': '名詞',
                 'word': 'sclerosis'},
               { 'def': 'dealing with things sensibly and realistically in a way that is based on practical '
                        'considerations.',
                 'ex': 'Diplomats negotiated a pragmatic compromise that preserved the fragile armistice.',
                 'meaning': '実利的な、実践的な、現実主義の',
                 'phonetic': '/præɡˈmæt.ɪk/',
                 'pos': '形容詞',
                 'word': 'pragmatic'},
               { 'def': 'a confusing and difficult problem or question.',
                 'ex': 'Balancing urban infrastructure expansion with biodiversity preservation is a modern conundrum.',
                 'meaning': '難問、ジレンマ、謎',
                 'phonetic': '/kəˈnʌn.drəm/',
                 'pos': '名詞',
                 'word': 'conundrum'}]},
  { 'category': 'society',
    'category_label': 'SOCIETY & FISCAL POLICY • 入試長文頻出テーマ',
    'dialogue': [ { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'イギリスで相続税の改革をめぐって農家の人たちがトラクターで大抗議デモをしているニュースを見ました！農地を受け継ぐのに税金がかかるって、なぜそんなに大問題になっているんですか？'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'これまでイギリスでは『家族経営の農場』は相続税が100%免除されていたんだ。でも政府が財政難でその免税枠を縮小しようとしたため、農家側が『土地は広くても現金収入は少ないから、農地を切り売りしないと税金が払えず農業が崩壊する！』と猛反発しているんだよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '土地の資産価値は高くても、手元にお金があるわけじゃないですもんね…でも政府側にも言い分はあるんですよね？'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'もちろん！大富豪や投資家が『相続税逃れ』のために農地を買い占めるケースが増えていて、格差を是正し、医療や教育の財源に回すべきだという正義があるんだ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'なるほど！『何世代も続く食料生産を守る』という地域の正義と、『富の固定化を防ぎ再分配する』という社会の正義がぶつかり合っているんですね。'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '完璧な整理だね、Nanamiさん！東大の後期や一橋・慶應の小論文で問われる『公平性（Equity）と持続可能性（Sustainability）の対立』そのものだよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '税金のニュースって数字ばかりで眠くなりそうでしたけど、社会の生き残りをかけたドラマなんですね！'}],
    'factcheck': [ { 'body': '非課税枠（nil-rate '
                             'band）は325,000ポンドで、主居住地控除（RNRB）を加えると最大100万ポンドまで控除可能ですが、これらは2009年以降凍結されており、ロンドン近郊の住宅価格高騰によって一般中産階級世帯が課税対象に巻き込まれる比率が急上昇しています。',
                     'title': '1. 英国の相続税（IHT）の現状'},
                   { 'body': 'フランスの経済学者ピケティが数百年分の富のデータを実証分析した結果、資本収益率（r）が実質経済成長率（g）を恒常的に上回るため、累進的な資産税や遺産税による再分配がなければ、富裕層の世襲資産が社会全体を支配すると論じました。',
                     'title': '2. トマ・ピケティの『21世紀の資本』理論'}],
    'faq': [ { 'a': '厳密には、遺産そのものに課税するのが Estate duty（英国の旧制度や米国の連邦遺産税）、遺産を受け取った相続人ごとに課税するのが Inheritance tax '
                    'ですが、現代の報道ではほぼ同義語として互換的に使われます。',
               'q': 'Inheritance tax（相続税）と Estate duty（遺産税）の違いは？'}],
    'headline_ja': '岐路に立つ相続税：富の格差、世代間公平、そして中産階級の資産承継を巡る論争',
    'pronunciation': [ {'meaning': '第1音節を強く発音 [ˈpruː.dənt]（プルーを強調）', 'phrase': 'prudent'},
                       {'meaning': '第2音節を強く発音 [ɪˈpɪt.ə.maɪz]（ピトを強調）', 'phrase': 'epitomize'}],
    'quiz': [ { 'correct_index': 0,
                'explanation': '【正解：A】<br>entrench は「（制度や格差を）強固に固定化する、定着させる」という意味で、同義語は A の solidifies です。Bの eliminate '
                               'は「排除する」、Cの fluctuate は「変動する」、Dの disguise は「偽装する」です。',
                'options': ['solidifies', 'eliminates', 'fluctuates', 'disguises'],
                'question': '文中の \'entrenches\' と最も近い意味の動詞はどれですか。<br><em>"...cautioning that repealing estate duties '
                            'inevitably <strong>entrenches</strong> dynastic wealth disparities across '
                            'generations."</em>'},
              { 'correct_index': 0,
                'explanation': '【正解：A】<br><code>With + O + 分詞（〜ing / p.p.）</code> は「Oが〜している状態で / '
                               'Oが〜であるため」という付帯状況や背景・原因を表す大学入試頻出構文です。ここではインフレ局面で税率の基準額が据え置かれたため、多くの一般的な持ち家層が増税枠に引き込まれているという客観的事実が、市民の強い不満の原因となっていることを端的に記述しています。',
                'options': [ '「〜という理由で / 〜の状況下で」という付帯状況・原因を表し、課税基準額の固定が引き起こした現実と市民の怒りの因果関係を説明している。',
                             '主節の主語（public resentment）と意味上の主語が一致していることを表す同格構文である。',
                             '「もし〜でなければ」という過去の事実に反する仮定法の条件節を導いている。',
                             '手段や道具（with a knife など）を表す純粋な道具格の前置詞句である。'],
                'question': '文4 <em>"With unindexed tax thresholds pulling thousands of modest homeowners into higher '
                            'fiscal brackets via fiscal drag, public resentment has intensified dramatically."</em> '
                            'における <strong>With + 名詞 + 分詞</strong> の構文的役割として最も適切なものはどれですか。'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br>文2に <em>"denounce it as an immoral double taxation on prudent households who '
                               'have already paid lifetime levies on hard-earned '
                               'earnings"</em>（懸命に稼いだ所得に対して既に生涯課税を納めてきた堅実な世帯に対する不道徳な二重課税であると非難している）と明記されています。ピケティを引用しているのは格差固定化を懸念する「進歩派の経済学者（文3）」です。',
                'options': [ '相続税を廃止すれば、海外からの富裕層移民が急増して労働力不足が解消されるから。',
                             '生涯にわたり懸命に稼いだ所得に対してすでに納税してきた堅実な家庭に対する「不道徳な二重課税」であるから。',
                             'ピケティの理論によれば、相続税が存在することで世襲的な格差がより一層固定化してしまうから。',
                             '地方自治体が独自に相続税を徴収する方が、福祉国家の再分配機能が高まるから。'],
                'question': '相続税の廃止または減税を主張する保守派・擁護論者の根拠として、本文で挙げられているものはどれですか。'}],
    'related_links': [ { 'desc': '農地・家族経営農場の承継税制（APR）見直しが地域産業に与える打撃。',
                         'relation': '【地方資産・家族経営ビジネスの関連論考】',
                         'title': 'Jeremy Clarkson on British Enterprise',
                         'url': '../../society/clarkson-business-red-tape/index.html'},
                       { 'desc': '王室財産制度と市民の納税義務における憲法上の公平性。',
                         'relation': '【公金と世襲財産の法的境界】',
                         'title': 'Judicial Review and Royal Security Funding',
                         'url': '../../law/royal-security-judicial-review/index.html'}],
    'sentences': [ { 'en': 'In a defining ideological address, Conservative leadership contender Kemi Badenoch '
                           'positioned comprehensive inheritance tax reform at the absolute center of her economic '
                           'manifesto.',
                     'ja': '象徴的なイデオロギー演説の中で、保守党党首候補のケミ・ベイドノック氏は、包括的な相続税改革を自身の経済マニフェスト（政権公約）の絶対的な中心に据えました。'},
                   { 'en': 'Advocates of abolishing the levy denounce it as an immoral double taxation on prudent '
                           'households who have already paid lifetime levies on hard-earned earnings.',
                     'ja': 'この課税の廃止を唱える支持者らは、生涯にわたり懸命に稼いだ所得に対してすでに税金を納めてきた慎み深い世帯に対する不道徳な二重課税であると非難しています。'},
                   { 'en': "Conversely, progressive economists invoke Thomas Piketty's seminal inequality thesis, "
                           'cautioning that repealing estate duties inevitably entrenches dynastic wealth disparities '
                           'across generations.',
                     'ja': 'これに対し進歩派の経済学者たちは、トマ・ピケティの記念碑的な格差論を引き合いに出し、遺産税の撤廃は世代を超えて世襲的な富の格差を不可避的に定着させてしまうと警告しています。'},
                   { 'en': 'With unindexed tax thresholds pulling thousands of modest homeowners into higher fiscal '
                           'brackets via fiscal drag, public resentment has intensified dramatically.',
                     'ja': 'インフレに連動しない課税基準額（しきい値）のせいで、財政ドラッグを通じて数千もの慎ましい住宅所有者が高額な税率区分に引きずり込まれており、市民の不満は劇的に高まっています。'},
                   { 'en': 'The legislative clash epitomizes the delicate philosophical equilibrium between '
                           'safeguarding family autonomy and sustaining the redistributive mechanisms of the modern '
                           'welfare state.',
                     'ja': 'この立法を巡る衝突は、家族の自律性を保護することと、現代福祉国家の再分配メカニズムを維持することとの間の、繊細な哲学的均衡を鮮明に体現しています。'}],
    'slug': 'inheritance-tax-reform-debate',
    'source_attribution': '英Financial Times紙およびThe Timesの財政政策特集に基づき、大学入試・学術英語学習用に編集・解説したものです。',
    'source_name': 'Financial Times / The Times (2026年10月5日)',
    'source_url': 'https://www.ft.com/content/inheritance-tax-reform-uk-2026',
    'subhead': 'ピケティの資本論から紐解く税制倫理。保守党党首候補の政策演説が浮き彫りにした財政と道徳の葛藤。',
    'syntax': [ { 'explanation': "文3の invoke Thomas Piketty's seminal thesis, cautioning that repealing estate "
                                 'duties... は、先行する動詞句に分詞構文（cautioning '
                                 'that...）を添えて「権威ある学説を引き合いに出しながら、同時に警告を発する」という知的な論述技法です。',
                  'meaning': '学術的権威を援用して論理を展開する構文',
                  'phrase': 'invoke A, cautioning that S V（Aを引用し、〜と警告する：付帯状況の分詞構文）'},
                { 'explanation': '文4の unindexed tax thresholds pulling modest homeowners... via fiscal drag '
                                 'は、基礎控除額が物価上昇に合わせて引き上げられないため、実質増税になる現象を指す大学入試頻出の経済時事用語です。',
                  'meaning': 'インフレによって税負担が自動増大する経済概念',
                  'phrase': 'fiscal drag（財政ドラッグ：名詞句）'}],
    'title': 'Inheritance Tax at the Crossroads: Wealth Disparity and Intergenerational Equity',
    'vocab': [ { 'def': 'an act of levying a tax, fee, or fine; impose a tax.',
                 'ex': 'The treasury introduced a new carbon levy on heavy aviation fuel.',
                 'meaning': '課税、徴税、税金（を課す）',
                 'phonetic': '/ˈlev.i/',
                 'pos': '名詞・動詞',
                 'word': 'levy'},
               { 'def': 'acting with or showing care and thought for the future.',
                 'ex': 'It is prudent to maintain an emergency reserve fund during volatile markets.',
                 'meaning': '慎重な、賢明な、堅実な',
                 'phonetic': '/ˈpruː.dənt/',
                 'pos': '形容詞',
                 'word': 'prudent'},
               { 'def': 'establish an attitude, habit, or position so firmly that change is very difficult.',
                 'ex': 'Entrenched bureaucratic customs often resist organizational modernization.',
                 'meaning': '強固に定着させる、固定化する',
                 'phonetic': '/ɪnˈtrentʃ/',
                 'pos': '動詞',
                 'word': 'entrench'},
               { 'def': 'bitter indignation at having been treated unfairly.',
                 'ex': 'Deep-seated resentment simmered among tenants over sudden rent increases.',
                 'meaning': '憤り、憤慨、怨恨',
                 'phonetic': '/rɪˈzent.mənt/',
                 'pos': '名詞',
                 'word': 'resentment'},
               { 'def': 'be a perfect example of; embody.',
                 'ex': 'Her graceful diplomacy epitomized the finest traditions of international statecraft.',
                 'meaning': '〜の典型である、要約する',
                 'phonetic': '/ɪˈpɪt.ə.maɪz/',
                 'pos': '動詞',
                 'word': 'epitomize'}]},
  { 'category': 'law',
    'category_label': 'LAW & BIOETHICS • 入試長文頻出テーマ',
    'dialogue': [ { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '病院の小児救急で、AIが『この子にはすぐ手術が必要です』と診断したのに、親が『AIなんて信用できないから拒否します』と言ったらどうなるのか…という高等法院の裁判ですね。これ、親の気持ちも分かります…'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '難しい問題だよね。医師の目視診断では見落としがちな微小な敗血症の兆候を、数百万件のデータを学習したAIが99%の確率で検知したとする。でも親にとっては『ブラックボックスの機械に子どもの命を預けたくない』と思うのは自然な感情だ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'もしAIの言う通りにして事故が起きたら誰の責任になるのか、という不安もありますよね。'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'まさに『説明責任（Accountability）と医師の最終判断権』が問われているんだ。英国法では『子どもの最善の利益』が何よりも優先されるから、親の同意権をどこまで司法が制限できるかが大論争になっているんだよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '英米法特有の『ギリック能力（未成年者本人の自己決定権）』の議論とも深く関わってくるんですね！'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '素晴らしい！慶應医学部や早慶・東大の生命倫理長文で、今まさに最もホットなテーマだよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'テクノロジーの進歩が、親権や人間の尊厳という法律の基本概念を問い直しているんですね。'}],
    'factcheck': [ { 'body': '同法第1条は、子どもの養育に関するあらゆる司法判断において「子どもの福祉が裁判所の最優先の考慮事項でなければならない（paramount '
                             'consideration）」と規定。親の親権（parental responsibility）は子どもの権利に従属すると解釈されています。',
                     'title': '1. 英国チルドレン・アクト（Children Act 1989）の法理'},
                   { 'body': '英国民保健サービス（NHS）では、放射線画像診断や集中治療室（ICU）での敗血症・急性腎不全予測AIの臨床試験が進んでいますが、最終判断責任は常に人間医師にあるとするガイダンス（MHRA）との整合性が課題となっています。',
                     'title': '2. NHSにおけるAIトリアージ・診断システムの導入現状'}],
    'faq': [ { 'a': '医師が治療方針を十分に説明し患者が納得して同意するのが大原則ですが、AIの深層ニューラルネットワークが超複雑な場合、医師自身も『なぜその判断に至ったか』を完全に説明できない（Explainable '
                    'AIの欠如）ため、同意の有効性が問われます。',
               'q': 'Informed Consent（インフォームド・コンセント）とAIの矛盾とは？'}],
    'headline_ja': '小児救急医療におけるAI診断：高等法院、親の同意権とアルゴリズムの説明責任を審理',
    'pronunciation': [ {'meaning': '第4音節を強く発音 [dɪˌtɪə.ri.əˈreɪ.ʃən]（レイを強調）', 'phrase': 'deterioration'},
                       {'meaning': '第1音節を強く発音 [ˈpær.ə.maʊnt]（パラを強調）', 'phrase': 'paramount'}],
    'quiz': [ { 'correct_index': 1,
                'explanation': '【正解：B】<br>文4の <em>"to safeguard the paramount best interests of the child"</em> '
                               'から、B（子どもの最優先の最善の利益を守ること）が正解です。',
                'options': [ 'The proprietary profit margins of AI software developers.',
                             'The paramount best interests of the child.',
                             'The religious beliefs held by the presiding judges.',
                             "The hospital's insurance reimbursement requirements."],
                'question': '英国家族法理において、裁判所が親の意思を無効化（override）できる最大の法的正当化事由は何ですか。<br><em>"Under British family '
                            'jurisprudence, judicial authorities are empowered to override parental prerogatives '
                            'whenever necessary to safeguard the paramount best interests of the child."</em>'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br><code>At issue is X</code> は法学・政治論説の定型表現で、「争点となっているのはXである」という意味の倒置構文（C + V + '
                               'S）です。本来の語順は <em>A proprietary deep-learning model ... is at issue.</em> '
                               'ですが、主語が修飾節を伴って非常に長いため、文末重心の原則および争点の強調のために補語 <code>At issue</code> が文頭に配置されています。',
                'options': [ '疑問文を作るための助動詞の倒置であり、文末にクエスチョンマークが省略されている。',
                             '前置詞句（At issue：争点となって）が文頭に出て、補語と動詞が主語の前に置かれた「C + V + S」の倒置構文である。',
                             '形式主語 it が省略された従属接続詞節である。',
                             '関係代名詞 whose が先行詞を欠いているため生じた文法破格である。'],
                'question': '文2 <em>"At issue is a proprietary deep-learning model whose predictive trajectory '
                            'advocated urgent, high-risk surgical intervention..."</em> の文頭に見られる文法構造（At issue '
                            'is...）の説明として最も適切なものはどれですか。'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br>epistemic は哲学・倫理学用語の '
                               'epistemology（認識論）から派生した形容詞で、「知識の、認識論的な、正当化された知識に関する」という意味です。AIが出力した推論結果が「人間医師の医学的知見と同等の正当な知識的権威を持ち得るのか」という、極めて現代的な医療倫理の核心概念を指しています。',
                'options': ['経済的・商業的な', '知識や認識に関する（認識論的な）', '外科的・解剖学的な', '秘密裏の・非公開の'],
                'question': '文5の <em>"governing physician accountability, informed consent, and the '
                            '<strong>epistemic</strong> authority of artificial intelligence in clinical '
                            'medicine."</em> における <strong>epistemic</strong> という学術語の意味として最も適切なものはどれですか。'}],
    'related_links': [ { 'desc': 'ニューラルネットワークの推論妥当性と、ブラックボックス化するアルゴリズムの信頼性。',
                         'relation': '【先端AI・計算科学の関連報道】',
                         'title': 'Resurrecting Extinct Biomechanics with Generative AI',
                         'url': '../../science/generative-ai-paleontology/index.html'},
                       { 'desc': '若年層疾患の早期発見における生体データ解析とインフォームド・コンセント。',
                         'relation': '【臨床診断・早期スクリーニング論】',
                         'title': 'Colorectal Cancer Rates Among Under-50s',
                         'url': '../../science/colorectal-cancer-under-50s/index.html'}],
    'sentences': [ { 'en': 'The High Court of Justice in London has initiated landmark proceedings examining whether '
                           'parents possess the legal entitlement to reject algorithmic treatment recommendations in '
                           'pediatric critical care.',
                     'ja': 'ロンドンの高等法院は、小児救急医療において親がアルゴリズムによる治療推奨を拒否する法的権利を有するかどうかを検証する、画期的な裁判手続きを開始しました。'},
                   { 'en': 'At issue is a proprietary deep-learning model whose predictive trajectory advocated '
                           'urgent, high-risk surgical intervention to avert catastrophic neurological deterioration '
                           'in an infant.',
                     'ja': '争点となっているのは独自の深層学習モデルであり、その予測経路は乳児の壊滅的な神経学的悪化を防ぐために、緊急かつリスクの高い外科的介入を提唱しました。'},
                   { 'en': 'The guardians contested the clinical recommendation, citing inherent algorithmic opacity '
                           'and demanding reliance solely on traditional human medical consensus.',
                     'ja': '保護者側は、アルゴリズム固有の不透明性（ブラックボックス問題）を引き合いに出し、従来の人間による医学的合意のみに依拠することを求めて臨床推奨に異議を唱えました。'},
                   { 'en': 'Under British family jurisprudence, judicial authorities are empowered to override '
                           'parental prerogatives whenever necessary to safeguard the paramount best interests of the '
                           'child.',
                     'ja': '英国の家族法理の下では、司法当局は子どもの「最善の利益」という最優先事項を保護するために必要な場合はいつでも、親の特権を無効化（介入）する権限を与えられています。'},
                   { 'en': 'The impending judgment will forge historic legal guidelines governing physician '
                           'accountability, informed consent, and the epistemic authority of artificial intelligence '
                           'in clinical medicine.',
                     'ja': '間近に迫った判決は、医師の説明責任、インフォームド・コンセント、そして臨床医学における人工知能の認識論的権威を規律する歴史的な法的指針を構築することになります。'}],
    'slug': 'ai-pediatric-diagnosis-consent',
    'source_attribution': '英BMJ（British Medical Journal）およびThe Guardianの司法・医療倫理報道に基づき、大学入試・学術英語学習用に編集・解説したものです。',
    'source_name': 'BMJ / The Guardian (2026年10月6日)',
    'source_url': 'https://www.theguardian.com/technology/2026/oct/06/high-court-ai-pediatric-diagnosis-consent',
    'subhead': '医療AIが下した救命判断を親が拒否できるか。子どもの最善の利益（Best Interests）と生命倫理の最前線。',
    'syntax': [ { 'explanation': '文2の At issue is a proprietary deep-learning model whose predictive trajectory... '
                                 'は、補語（At issue）が文頭に出たSVC倒置です。論説や判例評釈で「核心的争点」を導入する際の最も格式高い構文です。',
                  'meaning': '訴訟や学術論争の争点を強調する文頭倒置',
                  'phrase': 'At issue is A（問題となっているのはAである：倒置構文）'},
                { 'explanation': '文4の whenever necessary to safeguard the paramount best interests... は、whenever it is '
                                 'necessary to V の主語＋be動詞が省略された洗練された表現です。',
                  'meaning': '条件付き権限行使を表す公法英語',
                  'phrase': 'whenever necessary to V（〜するために必要な場合はいつでも：接続詞＋形容詞の省略構文）'}],
    'title': 'Algorithmic Diagnosis in Critical Care: High Court Evaluates Parental Consent',
    'vocab': [ { 'def': 'the fact of having a right to something; an amount to which a person has a right.',
                 'ex': 'Every child holds a universal entitlement to basic healthcare and primary education.',
                 'meaning': '権利、受給権、資格',
                 'phonetic': '/ɪnˈtaɪ.təl.mənt/',
                 'pos': '名詞',
                 'word': 'entitlement'},
               { 'def': 'the process of becoming progressively worse.',
                 'ex': "Physicians noted a sudden deterioration in the patient's respiratory function.",
                 'meaning': '悪化、劣化、衰退',
                 'phonetic': '/dɪˌtɪə.ri.əˈreɪ.ʃən/',
                 'pos': '名詞',
                 'word': 'deterioration'},
               { 'def': 'the quality of being difficult to understand or see through.',
                 'ex': 'The opacity of the proprietary credit rating algorithm drew regulatory scrutiny.',
                 'meaning': '不透明さ、あいまいさ、理解しにくさ',
                 'phonetic': '/əʊˈpæs.ə.ti/',
                 'pos': '名詞',
                 'word': 'opacity'},
               { 'def': "use one's authority to reject or cancel a decision or rule.",
                 'ex': "The appellate panel voted to override the lower court's procedural injunction.",
                 'meaning': '（決定や特権を）無効にする、くつがえす、優先する',
                 'phonetic': '/ˌəʊ.vəˈraɪd/',
                 'pos': '動詞',
                 'word': 'override'},
               { 'def': 'more important than anything else; supreme.',
                 'ex': 'The physical safety of civilian hostages remained of paramount importance.',
                 'meaning': '最優先の、最高の、至高の',
                 'phonetic': '/ˈpær.ə.maʊnt/',
                 'pos': '形容詞',
                 'word': 'paramount'}]},
  { 'category': 'science',
    'category_label': 'SCIENCE & MARINE CLIMATE • 入試長文頻出テーマ',
    'dialogue': [ { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '海の中の熱波って、水面だけじゃなくて水深数百メートルの暗い深海にまで達しているんですか？サンゴって南国の浅い海のイメージでした！'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'そう思うよね。でも地中海の冷たい深海には、何百年もかけてゆっくり育つ貴重な深海サンゴの森があるんだ。それが今、海底まで沈み込んだ温かい海水によって白化・死滅しているんだよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '水面が暑いだけなら生物も潜って逃げられそうですけど、深海まで熱くなったら逃げ場がどこにもないですね…'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'その通りなんだ。通常は温かい上層の水と冷たい下層の水の間に『水温躍層』という境界があって深海を守っているんだけど、近年の異常気象でそのバリアが崩壊して熱が深海に閉じ込められてしまったんだ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'サンゴが死ぬと、そこに隠れて暮らしていた魚やプランクトンも全滅して、漁業や地球全体の酸素循環にも響きますよね。'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '地球の気候システムが連鎖的に崩れる『不可逆的変化（Tipping Point）』の典型例だね。国公立の理系記述や共通テストの環境読解で最重要の論理展開だよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '目に見えない海の底で起きている異変を知ることができて、環境問題への危機感がぐっとリアルになりました！'}],
    'factcheck': [ { 'body': '地中海はジブラルタル海峡のみで大西洋と通じる閉鎖性海域であり、温暖化と蒸発によって高塩分・高密度の水塊が形成されます。しかし近年の気候変動により水温躍層（thermocline）が強化され、深海への酸素供給と熱循環が遮断される停滞現象が観測されています。',
                     'title': '1. 地中海の特異な海洋構造（閉鎖性海域）'},
                   { 'body': '欧州連合の海洋監視プログラムによると、2024年から2026年にかけて地中海西部およびティレニア海の深海層（水深300〜600m）で平年を1.5℃から2.2℃上回る水温異常が30日以上継続し、冷水性骨格生物の大量斃死が確認されました。',
                     'title': '2. コペルニクス海洋サービス（CMEMS）の観測値'}],
    'faq': [ { 'a': '熱帯サンゴは褐虫藻と共生して太陽光で光合成を行いますが、水深200〜1,000メートル以深に生息する冷水サンゴ（Lophelia '
                    'pertusaなど）は光のない完全な暗黒下でプランクトンを捕食して数千年かけて巨大な炭酸塩骨格を形成します。',
               'q': 'Cold-water corals（冷水サンゴ）と熱帯サンゴの違いは？'}],
    'headline_ja': '深海の熱波：地中海の深海サンゴ群を脅かす未知の水温上昇と生態系クライシス',
    'pronunciation': [ {'meaning': '第4音節を強く発音 [ˌɪn.fɪ.nɪˈtes.ɪ.məl]（テスを強調）', 'phrase': 'infinitesimal'},
                       {'meaning': '第2音節を強く発音 [ɪˈrep.ər.ə.bəl]（レパを強調、リペアラブルではない）', 'phrase': 'irreparable'}],
    'quiz': [ { 'correct_index': 0,
                'explanation': '【正解：A】<br>irreparable は「修復できない、回復不能の」という意味なので、反意語は A の remediable（治療・修復可能な、改善できる）です。',
                'options': ['remediable', 'unprecedented', 'catastrophic', 'subterranean'],
                'question': '文中の \'irreparable\' の反意語として最も適切なものはどれですか。<br><em>"...localized mortality events threaten '
                            '<strong>irreparable</strong> biodiversity loss across continental shelf '
                            'ecosystems."</em>'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br><code>Traditionally considered ..., S now face ...</code> '
                               'は科学論説で頻出する「通説・従来の前提（過去分詞構文）」と「最新の発見・深刻な異変（主節）」を鮮やかに対比させるレトリックです。「大気変動の影響を受けない安全な熱的避難所だと伝統的に信じられていたが、実際には深海サンゴ礁が壊死の危機に瀕している」という劇的な転換を表しています。',
                'options': [ '「〜を伝統的に考慮した後に」という能動の分詞構文である。',
                             '過去分詞（considered）から始まる分詞構文で、「従来は〜と考えられていたが、現在は…に直面している」という過去の常識と現在の危機的現実との対比を際立たせている。',
                             '主節の動詞 face の目的語が文頭に移動した目的語倒置である。',
                             '条件を表す if 節の倒置であり、仮定法過去を表している。'],
                'question': '文2 <em>"Traditionally considered thermal refuges insulated from atmospheric volatility, '
                            'deep-water cold-water coral reefs now face catastrophic physiological necrosis."</em> '
                            'の文頭構文に関する説明として最も適切なものはどれですか。'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br>文4に <em>"Because these ancient calcifying organisms grow at infinitesimal '
                               'annual rates, localized mortality events threaten irreparable biodiversity '
                               'loss..."</em>（これらの古代の石灰化生物は年間ごく微小な速度でしか成長しないため、局所的な死滅現象が回復不能の喪失を脅かす）と明記されており、成長速度の遅さが回復不能な被害の直接要因です。',
                'options': [ 'サンゴを捕食する新種の深海魚が異常繁殖しているため。',
                             '石灰化生物である深海サンゴの年間成長速度が極めて微小（infinitesimal）であり、一度破壊されると再生に膨大な年月を要するため。',
                             '海洋熱波によって海水の塩分濃度がゼロになってしまうため。',
                             '地中海の海底火山活動が活発化し、有毒ガスを噴出しているため。'],
                'question': '地中海の深海サンゴ群において、局所的な死滅が「修復不可能な生物多様性の喪失（irreparable biodiversity '
                            'loss）」につながる主な生物学的理由は何ですか。'}],
    'related_links': [ { 'desc': '人為的環境汚染物質や温度ストレスが生物個体の細胞・組織に及ぼす慢性疲弊。',
                         'relation': '【環境ストレスと生体影響の共通課題】',
                         'title': 'Colorectal Cancer Rates Among Under-50s',
                         'url': '../../science/colorectal-cancer-under-50s/index.html'},
                       { 'desc': '過去の海洋絶滅イベントの生体力学的モデルと現代の熱波データ解析。',
                         'relation': '【古環境と現代気候シミュレーション】',
                         'title': 'Resurrecting Extinct Biomechanics with Generative AI',
                         'url': '../../science/generative-ai-paleontology/index.html'}],
    'sentences': [ { 'en': 'Marine biologists conducting deep-submergence exploration in the Mediterranean Sea have '
                           'unveiled a disquieting oceanic phenomenon: protracted marine heatwaves penetrating '
                           'bathypelagic strata.',
                     'ja': '地中海で深海潜水探査を実施している海洋生物学者たちは、穏やかでない海洋現象を明らかにしました。それは、長期化する海洋熱波が漸深層（深海数百メートル）にまで侵入していることです。'},
                   { 'en': 'Traditionally considered thermal refuges insulated from atmospheric volatility, deep-water '
                           'cold-water coral reefs now face catastrophic physiological necrosis.',
                     'ja': '大気の変動から遮断された温度的避難所（サーマル・レフュジア）と従来みなされていた深海性の冷水サンゴ礁が、現在、壊滅的な生理的壊死に直面しています。'},
                   { 'en': 'Oceanographic telemetry reveals that suppressed vertical convection, exacerbated by '
                           'regional warming anomalies, traps suffocating pockets of deoxygenated, superheated brine.',
                     'ja': '海洋遠隔測定データは、地域的な温暖化の異常値によって悪化した鉛直対流の抑制が、酸素を失い過熱された塩水ポケットを深海に閉じ込めていることを明らかにしています。'},
                   { 'en': 'Because these ancient calcifying organisms grow at infinitesimal annual rates, localized '
                           'mortality events threaten irreparable biodiversity loss across continental shelf '
                           'ecosystems.',
                     'ja': 'これらの古代から続く石灰化生物は年間にごく微小な速度でしか成長しないため、局所的な死滅現象は大陸棚生態系全体に修復不可能な生物多様性の喪失をもたらす恐れがあります。'},
                   { 'en': 'Confronting this subsurface ecological emergency requires incorporating deep-ocean thermal '
                           'monitoring into global ocean governance treaties and dynamic conservation zones.',
                     'ja': 'この深海生態系の非常事態に対処するには、世界的な海洋統治条約や動的な海洋保護区の中に深海熱モニタリングを組み込むことが不可欠です。'}],
    'slug': 'mediterranean-marine-heatwaves',
    'source_attribution': '国際環境学術誌Nature Climate ChangeおよびScienceの共同海洋探査論文に基づき、大学入試・学術英語学習用に編集・解説したものです。',
    'source_name': 'Nature Climate Change / Science (2026年10月4日)',
    'source_url': 'https://www.nature.com/articles/s41558-026-med-heatwave',
    'subhead': '海面だけでなく水深数百メートルの暗黒街にまで達する熱波。気候変動が海洋熱塩循環に及ぼす不可逆的変容。',
    'syntax': [ { 'explanation': '文2の Traditionally considered thermal refuges insulated from atmospheric volatility, '
                                 'deep-water cold-water coral reefs now face... は、過去の学説（Traditionally '
                                 'considered...）を前提として置きつつ、現在の想定外の危機（now face...）を鮮やかに際立たせるパラグラフ冒頭の定番テクニックです。',
                  'meaning': 'かつての常識と現在の危機を対比させる導入構文',
                  'phrase': 'Traditionally considered A, S now face B（過去分詞の分詞構文＋時制対比）'},
                { 'explanation': '文4の Because these ancient calcifying organisms grow at infinitesimal annual rates, '
                                 'localized mortality events threaten irreparable... '
                                 'において、成長速度が「極微（infinitesimal）」である事実が、死滅が「修復不能（irreparable）」である結論の客観的根拠となっています。',
                  'meaning': '回復の困難さを論理づける修飾語法',
                  'phrase': 'infinitesimal annual rates（極微の年間成長速度：因果関係の前提）'}],
    'title': 'Abyssal Warmth: Marine Heatwaves Threaten Mediterranean Cold-Water Corals',
    'vocab': [ { 'def': 'inducing feelings of anxiety or worry.',
                 'ex': 'The satellite telemetry revealed a disquieting decline in polar ice pack density.',
                 'meaning': '不安にさせる、不穏な、胸騒ぎのする',
                 'phonetic': '/dɪsˈkwaɪə.tɪŋ/',
                 'pos': '形容詞',
                 'word': 'disquieting'},
               { 'def': 'the death of most or all of the cells in an organ or tissue due to disease or injury.',
                 'ex': 'Thermal shock induced rapid tissue necrosis across the entire coral colony.',
                 'meaning': '壊死、細胞死',
                 'phonetic': '/neˈkrəʊ.sɪs/',
                 'pos': '名詞',
                 'word': 'necrosis'},
               { 'def': 'the process of recording and transmitting the readings of an instrument.',
                 'ex': 'Acoustic telemetry allowed oceanographers to track shark migrations across the Pacific.',
                 'meaning': '遠隔測定（データ収集技術）',
                 'phonetic': '/təˈlem.ə.tri/',
                 'pos': '名詞',
                 'word': 'telemetry'},
               { 'def': 'extremely small; incalculably minute.',
                 'ex': 'Even an infinitesimal change in water salinity can disrupt delicate larval development.',
                 'meaning': '極微の、微小な、無限小の',
                 'phonetic': '/ˌɪn.fɪ.nɪˈtes.ɪ.məl/',
                 'pos': '形容詞',
                 'word': 'infinitesimal'},
               { 'def': 'impossible to rectify or repair.',
                 'ex': 'The dam burst caused irreparable destruction to historic downstream villages.',
                 'meaning': '修復できない、取り返しのつかない',
                 'phonetic': '/ɪˈrep.ər.ə.bəl/',
                 'pos': '形容詞',
                 'word': 'irreparable'}]},
  { 'category': 'science',
    'category_label': 'SCIENCE & ARTIFICIAL INTELLIGENCE • 入試長文頻出テーマ',
    'dialogue': [ { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '古生物の化石に生成AIを使うって記事、すごくワクワクしました！恐竜や大昔の動物がどう歩いていたかをAIが動画みたいに再現できるんですか？'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'そうなんだよ。昔は骨の形から学者が『たぶんこう歩いていただろう』と想像するしかなかったけれど、最新のディープラーニングは骨の関節にかかる物理的な負荷や重力を何億回もシミュレーションして、最もエネルギー効率の良い歩き方を自動計算するんだ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'AIが骨格のデータを元に、自然と歩き方を『学習』しちゃうんですね！でも、本物の生きてる姿を見られないのに、本当に正しいってどうやって確かめるんですか？'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '鋭い疑問だね！研究者たちはまず、今生きているダチョウやワニの骨格データだけでAIに走らせてみて、実際の動きと一致するかどうかを厳密に検証しているんだ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'なるほど！現代の生物で答え合わせをして、精度を証明してから絶滅生物に応用するわけですね。'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '科学論文における『モデルの妥当性検証』の王道だね。共通テストや理系英語で『仮説→検証プロトコル→限界の考察』という論理を追うのにぴったりのテーマだよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '化石という太古の過去と、生成AIという最先端の未来がつながるなんて、知的好奇心が刺激されます！'}],
    'factcheck': [ { 'body': 'マンチェスター大学のWilliam Sellers教授らの研究（PeerJ '
                             '2017）では、骨の応力解析からティラノサウルスの最高速度は時速27km程度（速歩き〜軽いジョギング）と算出されており、全速力で走れば自重（約7〜9トン）による負荷で下肢骨が骨折することが示されました。',
                     'title': '1. ティラノサウルスの走行速度論争'},
                   { 'body': '現生の鳥類（ダチョウやエミュー）やワニ類の筋電図・バイオメカニクスデータを訓練データとして強化学習（Reinforcement '
                             'Learning）モデルに与え、化石骨格の腱付着部痕（muscle scars）から最もエネルギー効率の高い歩様（gait）を自律的に探索させる研究が急進展しています。',
                     'title': '2. 生成AIによる筋骨格アラインメント技術'}],
    'faq': [ { 'a': '化石の内部（頭蓋骨の脳室や関節内部の海綿骨構造）を岩石を割ることなく非破壊でスキャンできるため、生前の可動域や咬合力（噛む力）をニュートン力学と筋骨格シミュレーションで精密に再現できるようになりました。',
               'q': '古生物学でCTスキャンやAIを使うメリットは？'}],
    'headline_ja': '絶滅生物の運動を蘇らせる：古生物学における生成ディープラーニングと生体力学の融合',
    'pronunciation': [ {'meaning': '第1音節を強く発音 [ˈplɔː.zə.bəl]（プローを強調）', 'phrase': 'plausible'},
                       {'meaning': '第2音節を強く発音 [diːˈbʌŋk]（バンクを強調）', 'phrase': 'debunk'}],
    'quiz': [ { 'correct_index': 0,
                'explanation': '【正解：A】<br>debunk は「誤りや俗説の化けの皮を暴く」という意味なので、A（広く信じられている誤解の虚偽性を暴く）が正解です。',
                'options': [ 'Expose the falseness of a widely held misconception.',
                             'Replicate an ancient fossil using 3D printing tools.',
                             'Extrapolate future climate changes from historic rocks.',
                             'Celebrate the achievements of cinematic entertainment.'],
                'question': '文中の \'debunk\' の意味として最も適切なものはどれですか。<br><em>"The computational findings '
                            '<strong>debunk</strong> long-standing cinematic caricatures, demonstrating that massive '
                            'predatory carnivores prioritized energy conservation..."</em>'},
              { 'correct_index': 2,
                'explanation': '【正解：C】<br><code>prioritize A over B</code> '
                               'は「BよりもAを優先する」という基本かつ重要構文です。巨大な肉食恐竜（ティラノサウルス等）が、映画で描かれるような「時速50キロで疾走する描写」とは異なり、無駄なエネルギー浪費を抑える生体力学的制約を優先していたことが計算科学によって示されたと述べています。',
                'options': [ '猛烈な追跡速度を出すために、エネルギーの節約を完全に犠牲にした。',
                             '追跡速度の速さとエネルギーの節約を同等に重要視していた。',
                             '猛スピードでの獲物の追跡よりも、エネルギーの効率的節約を優先させていた。',
                             '映画のような迫力ある動きを再現するために、筋肉の質量を優先させた。'],
                'question': '文4 <em>"demonstrating that massive predatory carnivores prioritized energy conservation '
                            'over breakneck pursuit speeds."</em> における <strong>prioritized A over B</strong> '
                            'の意味として最も適切なものはどれですか。'},
              { 'correct_index': 1,
                'explanation': '【正解：B】<br>文5に <em>"transforming descriptive natural history into a predictive '
                               'experimental '
                               'discipline"</em>（記述的な自然史を予測的な実験科学へと変革している）と明記されています。過去の骨格標本を分類・スケッチするだけの学問から、物理シミュレーションとAIによって機能や運動を予測・検証する学問への質的転換が強調されています。',
                'options': [ '化石を物理的に発掘する必要が完全に不要になったこと。',
                             '単なる化石の外見を記述・スケッチする従来の「記述的自然史」から、仮説を検証・予測できる「実験的科学」へと学問を進化させたこと。',
                             '絶滅した恐竜のクローンを遺伝子工学によって実際に再生することに成功したこと。',
                             '映画産業向けに、よりリアルで恐ろしいCGモンスターを安価に制作できるようになったこと。'],
                'question': '古生物学において深層学習（生成AI）を導入したことの学術的意義として、文末で述べられているものはどれですか。'}],
    'related_links': [ { 'desc': '医療現場と進化計算におけるニューラルネットワークの予測精度とブラックボックス問題。',
                         'relation': '【AI推論の妥当性と説明責任】',
                         'title': 'Algorithmic Diagnosis in Critical Care',
                         'url': '../../law/ai-pediatric-diagnosis-consent/index.html'},
                       { 'desc': '太古の絶滅イベントにおける海洋環境データと現代の生態系モデリング。',
                         'relation': '【地球環境と古生物シミュレーション】',
                         'title': 'Mediterranean Marine Heatwaves Threaten Deep Corals',
                         'url': '../../science/mediterranean-marine-heatwaves/index.html'}],
    'sentences': [ { 'en': 'Paleobiologists collaborating with computer scientists have deployed sophisticated '
                           'generative neural networks to reconstruct the dynamic locomotion of extinct terrestrial '
                           'vertebrates.',
                     'ja': '古生物学者たちはコンピュータ科学者と共同で、洗練された生成ニューラルネットワークを活用し、絶滅した陸生脊椎動物の動的な運動（歩行・走行）を再構築することに成功しました。'},
                   { 'en': 'Because soft tissues rarely survive fossilization intact, estimating muscle mass and joint '
                           'elasticity in apex theropods has historically generated fierce anatomical contention.',
                     'ja': '軟部組織が化石化の過程で無傷のまま残ることは稀であるため、大型獣脚類における筋肉量や関節の弾力性を推定することは、歴史的に激しい解剖学的論争を生み出してきました。'},
                   { 'en': 'By synthesizing high-resolution computed tomography scans with evolutionary physics '
                           'simulations, algorithmic pipelines generate biomechanically plausible movement '
                           'constraints.',
                     'ja': '高解像度のコンピュータ断層撮影（CT）スキャンと進化物理シミュレーションを統合することにより、アルゴリズムのパイプラインは生体力学的に妥当な運動制約条件を導き出します。'},
                   { 'en': 'The computational findings debunk long-standing cinematic caricatures, demonstrating that '
                           'massive predatory carnivores prioritized energy conservation over breakneck pursuit '
                           'speeds.',
                     'ja': 'この計算科学的知見は長年の映画的カリカチュア（誇張された描写）の誤りを暴き、巨大な肉食捕食者が猛スピードの追跡よりもエネルギーの節約を優先していたことを実証しています。'},
                   { 'en': 'This computational paradigm illustrates how machine learning transcends mere statistical '
                           'extrapolation, transforming descriptive natural history into a predictive experimental '
                           'discipline.',
                     'ja': 'この計算科学のパラダイムは、機械学習が単なる統計的予測（外挿）を超越して、記述的な自然史を予測的な実験科学へと変革している様子を鮮やかに示しています。'}],
    'slug': 'generative-ai-paleontology',
    'source_attribution': '国際科学誌Nature Machine Intelligenceの最新計算生物学論文に基づき、大学入試・学術英語学習用に編集・解説したものです。',
    'source_name': 'Nature Machine Intelligence (2026年10月5日)',
    'source_url': 'https://www.nature.com/articles/s42256-026-paleo-ai',
    'subhead': '不完全な化石骨格から恐竜の走行を再構築する最新AI技術。計算科学が切り拓く仮説検証の新たな地平。',
    'syntax': [ { 'explanation': '文4の massive predatory carnivores prioritized energy conservation over breakneck '
                                 'pursuit speeds は、進化論や行動生態学で「何を犠牲にして何を選んだか（トレードオフ）」を明快に論述する最重要フレーズです。prefer A to B や '
                                 'choose A rather than B との書き換えが問われます。',
                  'meaning': '行動や進化戦略の選択・優先順位を論じる構文',
                  'phrase': 'prioritized A over B（BよりもAを優先した）'},
                { 'explanation': '文5の transforming descriptive natural history into a predictive experimental '
                                 'discipline は、単なる記録・分類（descriptive）から、仮説を検証可能な科学（predictive experimental '
                                 'discipline）への飛躍を象徴する力強い表現です。',
                  'meaning': '学問分野の革新や質的変化を記述する動詞句',
                  'phrase': 'transform A into B（AをBへと変容・昇華させる）'}],
    'title': 'Resurrecting Extinct Biomechanics: Generative Deep Learning in Paleontology',
    'vocab': [ { 'def': 'movement or the ability to move from one place to another.',
                 'ex': 'Researchers studied the bipedal locomotion of flightless birds on varied inclines.',
                 'meaning': '運動（移動・歩行）、移動能力',
                 'phonetic': '/ˌləʊ.kəˈməʊ.ʃən/',
                 'pos': '名詞',
                 'word': 'locomotion'},
               { 'def': 'seeming reasonable or probable.',
                 'ex': 'The paleontologist offered a plausible explanation for the sudden extinction of the fauna.',
                 'meaning': 'もっともらしい、妥当な、説得力のある',
                 'phonetic': '/ˈplɔː.zə.bəl/',
                 'pos': '形容詞',
                 'word': 'plausible'},
               { 'def': 'expose the falseness or hollowness of a myth, idea, or belief.',
                 'ex': 'Subsequent genetic sequencing debunked the fraudulent archaeological claim.',
                 'meaning': '（誤信や誇張の）誤りを暴く、正体を暴く',
                 'phonetic': '/diːˈbʌŋk/',
                 'pos': '動詞',
                 'word': 'debunk'},
               { 'def': 'a picture, description, or imitation of a person in which certain striking characteristics '
                        'are exaggerated.',
                 'ex': 'Popular media often presents an unrealistic caricature of lone genius scientists.',
                 'meaning': '風刺画、誇張された描写',
                 'phonetic': '/ˈkær.ɪ.kə.tʃʊər/',
                 'pos': '名詞',
                 'word': 'caricature'},
               { 'def': 'the action of estimating or concluding something by assuming that existing trends will '
                        'continue.',
                 'ex': 'Simple linear extrapolation failed to predict the abrupt collapse of the fishery stock.',
                 'meaning': '外挿、既知データからの推測',
                 'phonetic': '/ɪkˌstræp.əˈleɪ.ʃən/',
                 'pos': '名詞',
                 'word': 'extrapolation'}]},
  { 'category': 'world',
    'category_label': 'WORLD & RESOURCE DIPLOMACY • 入試頻出テーマ',
    'dialogue': [ { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'EVやスマートフォンに必要なリチウムや希土類（レアアース）を巡って、アメリカやヨーロッパ、日本が『同志国だけのサプライチェーン同盟』を結ぼうとしているニュースですね。'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'そうなんだ。電気自動車のバッテリーや風力発電には莫大なレアメタルが必要なんだけど、その採掘や精錬の大部分を一握りの特定の国に依存している。もし輸出を止められたら先進国の脱炭素が一瞬でストップしてしまうんだよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'だから信頼できる民主主義国同士だけで優先的に融通し合おう、というわけですね。でもそれって、これまでの自由貿易とは違うんですか？'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'そこが入試の法学・経済長文の核心！世界貿易機関（WTO）の最重要ルールである『最恵国待遇（どの国も差別せず平等に扱う原則）』に反するんじゃないか、と批判されているんだ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'なるほど！『自国の経済安全保障を守るためのブロック化』と、『世界全体で平等に取引する国際貿易法』が真正面からぶつかり合っているんですね。'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'その通り！東大・一橋や早慶の政経・法学部で頻出する『ポスト・グローバリゼーションの国際秩序』の基本構図だよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'スマホのバッテリーの原料から、世界の通商ルールや同盟関係の危機が見えてきてすごく面白いです！'}],
    'factcheck': [ { 'body': 'IEAの報告書によると、2040年までにネットゼロを達成するには重要鉱物の需要が現在の4倍以上に跳ね上がります。特にグラファイトや希土類の製錬においては単一国への依存度が80%を超えており、供給網の多角化（diversification）がG7・欧州連合の最重要国家課題となっています。',
                     'title': '国際エネルギー機関（IEA）重要鉱物レビュー2026年知見'}],
    'faq': [ { 'a': 'リチウムや希土類は世界各地の地下に存在しますが、鉱石から純度の高い金属を抽出・製錬する工程には膨大な化学薬品、電力、環境負荷が伴います。過去数十年間に環境規制が厳格な欧米が製錬から撤退した結果、特定国が製錬シェアの7〜9割を握ることとなり、これが戦略的チョークポイントとなっているためです。',
               'q': 'なぜ鉱物の『採掘』だけでなく『製錬（refining）』が問題視されるのですか？'},
             { 'a': '単に「環境保護のためにEVを推進すべきだ」という単純論に終始せず、「エネルギー転換が新たな原材料供給網の依存と地政学的摩擦を生む」という複眼的な視点（Trade-off）を示すと、採点官に極めて高い知的好奇心と分析力をアピールできます。',
               'q': '大学入試の自由英作文でこのテーマが出題された時のポイントは？'}],
    'headline_ja': '重要鉱物を巡る地政学：欧米諸国、サプライチェーン強靱化と同盟協定を締結',
    'pronunciation': [ {'meaning': '第2音節強調 [kɜːˈteɪl]（先頭アクセントではない）', 'phrase': 'curtail structural → 「カーテイル・ストラクチュラル」'},
                       { 'meaning': '語頭の a- [eɪ] を明瞭に発音し、否定接頭辞を際立たせる',
                         'phrase': 'asymmetric → 「エイシメトリック」 [ˌeɪ.sɪˈmet.rɪk]'}],
    'quiz': [ { 'correct_index': 0,
                'explanation': '【正解：A】<br>curtail は「削減する、切り詰めて抑制する」という意味のフォーマル動詞で、同義語は A の diminish（減少させる、小さくする）や '
                               'reduce です。B の exaggerate は「誇張する」、C の subsidize は「補助金を出す」、D の commence は「開始する」です。',
                'options': ['diminish', 'exaggerate', 'subsidize', 'commence'],
                'question': '文中の \'curtail\' と最も意味が近い動詞はどれですか。<br><em>"...partnership to <strong>curtail</strong> '
                            'structural vulnerabilities in the global supply of rare earths..."</em>'},
              { 'correct_index': 0,
                'explanation': '【正解：A】<br><code>harmonize A with B</code> '
                               'は「AとBを調和・整合させる」という意味です。サプライチェーン自国保護のための税制優遇（protectionist tax '
                               'incentives）と、WTOが定める内外無差別（non-discrimination）の通商原則との整合性を保つという国際経済法上の難題を正確に説明した A '
                               'が正解です。',
                'options': [ '自国の重要鉱物産業を保護するための減税措置を、WTOの「自由かつ無差別な通商原則」に違反しないよう整合させる必要がある。',
                             '世界貿易機関（WTO）を速やかに脱退して、他国からの鉱物輸入を全面的に禁止すべきである。',
                             'すべての税制優遇措置を廃止して、純粋な市場原理のみに鉱物採掘を委ねるべきである。',
                             '国内産業の保護を優先するため、環境保護基準を国際基準よりも大幅に引き下げる必要がある。'],
                'question': '文4 <em>"requires harmonizing protectionist tax incentives with World Trade Organization '
                            'non-discrimination mandates."</em> の論理的趣旨として最も適切なものはどれですか。'},
              { 'correct_index': 0,
                'explanation': '【正解：A】<br>文2に <em>"While the transition toward renewable energy mandates unprecedented '
                               'volumes of lithium, cobalt, and nickel, geographic concentration of refining '
                               'capacities has intensified geopolitical anxieties."</em> '
                               'と明記されており、需要急増と製錬能力の地理的寡占（集中）が地政学的不安の直接原因です。',
                'options': [ 'クリーンエネルギーへの移行に伴い鉱物需要が激増する一方、製錬加工能力が特定の地域に極度に集中していること。',
                             '世界中の鉱山においてリチウムとコバルトが完全に枯渇し、代替金属が一切存在しないため。',
                             '民間鉱山企業が過度な環境保護運動により採掘ライセンスを自主返上したため。',
                             'WTO加盟国すべてが二酸化炭素の排出量をゼロにすることに合意したため。'],
                'question': '欧米諸国が重要鉱物の安全保障パートナーシップを締結するに至った最大の構造的要因は何ですか。'}],
    'related_links': [ { 'desc': '非対称戦争における抑止力強化とNATO同盟国の相互防衛メカニズム。',
                         'relation': '【安全保障同盟の変容】',
                         'title': '米戦略爆撃機のフェアフォード再配置と欧州防衛抑止力',
                         'url': '../../world/raf-fairford-bomber-redeployment/index.html'},
                       { 'desc': '防衛産業の調達法制と公的説明責任の法的バランス論議。',
                         'relation': '【国家防衛と産業基盤】',
                         'title': '英国議会、100億ポンド防空シールド調達を審議',
                         'url': '../../law/air-defence-shield/index.html'}],
    'sentences': [ { 'en': 'Western industrial democracies have formalized a multilateral mineral security partnership '
                           'to curtail structural vulnerabilities in the global supply of rare earths and critical '
                           'metals.',
                     'ja': '欧米の主要先進国は、希土類（レアアース）および重要金属の世界的な供給における構造的脆弱性を軽減するため、多国間の鉱物安全保障パートナーシップを正式に発足させました。',
                     'no': 1},
                   { 'en': 'While the transition toward renewable energy mandates unprecedented volumes of lithium, '
                           'cobalt, and nickel, geographic concentration of refining capacities has intensified '
                           'geopolitical anxieties.',
                     'ja': '再生可能エネルギーへの移行が前例のない量のリチウム、コバルト、ニッケルを要求する一方で、製錬能力の地理的集中が地政学的な不安を高めています。',
                     'no': 2},
                   { 'en': 'Under the prospective agreement, signatories pledge preferential trade subsidies and '
                           'standardized environmental safeguards to foster resilient alternative extraction '
                           'corridors.',
                     'ja': '締結予定の協定に基づき、署名国は強靭な代替採掘回廊を育成するため、優遇貿易補助金と標準化された環境保護措置を誓約しています。',
                     'no': 3},
                   { 'en': 'Economists emphasize that shielding strategic domestic industries from asymmetric export '
                           'restrictions requires harmonizing protectionist tax incentives with World Trade '
                           'Organization non-discrimination mandates.',
                     'ja': '経済学者らは、非対称的な輸出規制から戦略的な国内産業を保護するには、保護主義的な税制優遇措置と世界貿易機関（WTO）の無差別原則（内国民待遇）とを調和させることが不可欠であると強調しています。',
                     'no': 4},
                   { 'en': 'Ultimately, raw material diplomacy is fundamentally redrawing the landscape of '
                           'multilateral alliances, transforming resource access into the definitive currency of '
                           'twenty-first-century statecraft.',
                     'ja': '最終的に、原材料を巡る外交は多国間同盟の構図を根本から塗り替えつつあり、資源へのアクセスを21世紀の国家統治術における決定的な通貨へと変容させています。',
                     'no': 5}],
    'slug': 'critical-minerals-geopolitics',
    'source_attribution': 'Financial Times (Commodities & Geopolitics Desk) / Reuters Global Business',
    'source_name': 'Financial Times / Reuters (Oct 4, 2026)',
    'source_url': 'https://www.ft.com/content/critical-minerals-geopolitics-alliance',
    'subhead': '脱炭素社会と経済安全保障を握るリチウム・希土類の囲い込み。資源外交と国際通商法の論理。',
    'syntax': [ { 'explanation': '文2の構文。再生可能エネルギーが膨大な鉱物を必要とするという【客観的要求】と、製錬の地理的偏在がもたらす【地政学的不安】という2つの現実を対比させています。',
                  'meaning': '〜である一方で、〜である',
                  'phrase': "While S V ..., S' V'...（事実の対比）"},
                { 'explanation': '文5の動詞句。原材料外交が、単なる商取引から『21世紀の国家統治における決定的な通貨（外交カード）』へと質的変化を遂げたことを格調高く宣言する表現です。',
                  'meaning': 'AをBへと変容させる',
                  'phrase': 'transform A into B'}],
    'title': 'The Geopolitics of Critical Minerals: Western Democracies Forge Supply Chain Pacts',
    'vocab': [ { 'def': 'to reduce in extent or quantity; impose a restriction on',
                 'ex': 'Government policies must curtail structural economic vulnerabilities.',
                 'meaning': '削減する、切り詰める、抑制する',
                 'phonetic': '[kɜːˈteɪl]',
                 'pos': '他動詞',
                 'word': 'curtail'},
               { 'def': 'to give official permission or require something by law or necessity',
                 'ex': 'The ambitious environmental treaty mandates zero carbon emissions by 2050.',
                 'meaning': '義務付ける、要求する、権限を与える',
                 'phonetic': '[ˈmæn.deɪt]',
                 'pos': '他動詞・名詞',
                 'word': 'mandate'},
               { 'def': 'having two sides or halves that are not the same; unbalanced',
                 'ex': 'Asymmetric trade tariffs can provoke unpredictable reciprocal retaliations.',
                 'meaning': '非対称の、不均衡な',
                 'phonetic': '[ˌeɪ.sɪˈmet.rɪk]',
                 'pos': '形容詞',
                 'word': 'asymmetric'},
               { 'def': 'giving or involving a practical advantage or favor to someone',
                 'ex': 'Allied nations established preferential customs duties for raw materials.',
                 'meaning': '優先的な、優遇の、特恵の',
                 'phonetic': '[ˌpref.ərˈen.ʃəl]',
                 'pos': '形容詞',
                 'word': 'preferential'},
               { 'def': 'the skillful management of state affairs and international diplomacy',
                 'ex': 'Masterful statecraft requires balancing domestic stability with foreign commitments.',
                 'meaning': '国家統治術、外交手腕、経国策',
                 'phonetic': '[ˈsteɪt.krɑːft]',
                 'pos': '名詞',
                 'word': 'statecraft'}]},
  { 'category': 'world',
    'category_label': 'WORLD & MARITIME DIPLOMACY • 入試頻出テーマ',
    'dialogue': [ { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '地球温暖化で北極の氷が溶けて、船が通れる新しい航路（北極海航路）ができているというニュースですね！スエズ運河を通るより何千キロも近道になるなら、世界中の船にとって大チャンスじゃないですか？'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '距離的にはヨーロッパとアジアを結ぶ移動時間が4割も短縮できる夢のルートなんだ。でも問題は『この海を誰が支配するのか』という国際法の領有権争いなんだよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '北極海って誰かの国の海なんですか？公海（みんなの海）じゃないんですか？'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '国連海洋法条約（UNCLOS）の第234条に『氷に覆われた海域では、環境保全のために沿岸国が特別な規制を敷いてよい』という条項があるんだ。ロシアなどはそれを根拠に『通行料を払え、自国の許可が必要だ』と主張している。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': 'でもアメリカや欧州は『航行の自由（Freedom of Navigation）があるから自由に航行できるはずだ』と反論しているんですね。'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'まさにその通り！温暖化で氷が消えたら『氷に覆われた海域』と言えるのかという条約解釈の争いから、軍艦の通航を巡る安保対立まで絡んでいるんだ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '地球温暖化という環境問題が、新しい地政学的紛争の火種になっているのが本当によく分かりました！'}],
    'factcheck': [ { 'body': '欧州連合の気候監視機関コペルニクスによると、北極海の海氷面積は過去30年で最低水準を更新し続けており、夏季の無氷期間（ice-free '
                             'window）は従来の3週間から2ヶ月以上に拡大。航海距離が最大40%削減されるため、環境保護と軍事的自由航行権の衝突が急増しています。',
                     'title': '北極評議会（Arctic Council）と航行データ2026'}],
    'faq': [ { 'a': '『氷結地域（Ice-covered '
                    'areas）』に関する条項で、厳しい気候条件と氷によって航行が極めて危険で海洋環境被害が不可逆となりうる海域において、沿岸国が非差別的な公害防止法令を制定・行使できる特別権限を認めたものです。沿岸国はこの条文を主権拡大の根拠とし、他国は公海自由の侵害だと反発しています。',
               'q': '国連海洋法条約（UNCLOS）第234条とはどのような規定ですか？'},
             { 'a': '近年、難関大入試では英語の試験であっても「地理・政治経済の基礎知識」を前提とした英文が頻出します。北極航路、スエズ運河、マラッカ海峡などのチョークポイントの地理的把握は、英語長文の読解スピードを劇的に引き上げます。',
               'q': '共通テストや二次試験での地理・現代社会・英語のクロスカリキュラム出題とは？'}],
    'headline_ja': '融解する氷と角逐する領海：北極海航路の開放と国連海洋法条約（UNCLOS）を巡る主権衝突',
    'pronunciation': [ { 'meaning': '第1音節にアクセント。tのフラッピング（軽いラ行音）に注意。',
                         'phrase': 'littoral states → 「リトラル・ステイツ」 [ˈlɪt.ər.əl]'},
                       { 'meaning': '第3音節 [dʒen] に主アクセント。',
                         'phrase': 'anthropogenic → 「アンスロポジェニック」 [ˌæn.θrə.pəˈdʒen.ɪk]'}],
    'quiz': [ { 'correct_index': 0,
                'explanation': '【正解：A】<br>abbreviate は「短縮する、要約する」という意味で、ここでは航海時間を短くすることを指しているため A の '
                               'shortens（短縮する）が正解です。B の prolong は「延長する」、C の postpone は「延期する」です。',
                'options': ['shortens', 'prolongs', 'postpones', 'standardizes'],
                'question': '文中の \'abbreviates\' と最も意味が近い動詞はどれですか。<br><em>"...significantly '
                            '<strong>abbreviates</strong> transit times between European ports and East Asian '
                            'industrial centers..."</em>'},
              { 'correct_index': 0,
                'explanation': '【正解：A】<br>文3で沿岸国が国連海洋法条約234条を援用して管轄権と通行料（levies）を主張し、文4で他国が国際慣習法上の「妨げられない通過通航権（unhindered '
                               'transit passage）」を主張している構図が明記されています。',
                'options': [ '沿岸国が氷海環境保護を名目に規制・課徴金権限を主張するのに対し、航行派は国際海峡における無制限の通過通航権を主張している点。',
                             '北極海に生息するホッキョクグマの保護区をどちらの領土に設置するかを巡る対立。',
                             '商船の燃料として原子力エンジンを採用することを国際海事機関が認めるか否かの対立。',
                             '東アジア諸国の造船会社がヨーロッパの港湾施設を無許可で買収したことに対する対立。'],
                'question': '文3と文4における、沿岸国（littoral states）と航行の自由派（freedom-of-navigation '
                            'advocates）の対立点として最も適切なものはどれですか。'},
              { 'correct_index': 0,
                'explanation': '【正解：A】<br>anthropogenic（人為的な）気候変動によって「かつて航行不能（impassable）だった氷海」が現実の航路になったことで、既存の国連海洋法条約などの条約解釈が揺らぎ、国際関係の新たな火種（flashpoint）になっていることを述べています。',
                'options': [ '人間活動が引き起こした気候変動が、過去に結ばれた国際条約の前提を崩し、新たな法的・地政学的対立を生み出していること。',
                             '地球温暖化を防止する条約を結べば、すべての軍事衝突が直ちに終息すること。',
                             '北極海航路の開設により、国際公法の専門家が不要になること。',
                             '氷床が融解しても、各国の領海警備隊の管轄区域には一切の変化が生じないこと。'],
                'question': '文末 <em>"anthropogenic climate shifts destabilize established treaties"</em> '
                            'が含意する学術的メッセージとして最も適切なものはどれですか。'}],
    'related_links': [ { 'desc': '脱炭素社会と経済安全保障を握る重要資源の獲得競争と通商法。',
                         'relation': '【資源・通商地政学】',
                         'title': '重要鉱物を巡る地政学：欧米諸国、サプライチェーン強靱化協定を締結',
                         'url': '../../world/critical-minerals-geopolitics/index.html'},
                       { 'desc': '海水温上昇と海洋生態系危機の因果関係分析。',
                         'relation': '【地球環境危機の連鎖】',
                         'title': '地中海の海洋熱波、深海性サンゴ群集を直撃',
                         'url': '../../science/mediterranean-marine-heatwaves/index.html'}],
    'sentences': [ { 'en': 'Rapid thermal degradation of polar ice sheets has abruptly transformed the previously '
                           'impassable Northern Sea Route into a viable maritime commercial corridor.',
                     'ja': '極地の氷床の急速な熱的劣化（融解）により、かつて航行不能であった北極海航路が実行可能な海上商業回廊へと突如変貌を遂げました。',
                     'no': 1},
                   { 'en': 'Shipping conglomerates project that navigating through Arctic waters significantly '
                           'abbreviates transit times between European ports and East Asian industrial centers, '
                           'bypassing traditional equatorial chokepoints.',
                     'ja': '海運複合企業は、北極海海域を航行することで、伝統的な赤道直下のチョークポイント（要衝）を迂回し、欧州の港湾と東アジアの工業拠点間の輸送時間を劇的に短縮できると予測しています。',
                     'no': 2},
                   { 'en': 'However, littoral states assert expansive regulatory jurisdiction over adjacent straits, '
                           'invoking Article 234 of the United Nations Convention on the Law of the Sea to enforce '
                           'strict ice-navigation levies.',
                     'ja': 'しかし沿岸諸国は、国連海洋法条約（UNCLOS）第234条を引き合いに出して厳格な氷海航行課徴金を課すなど、隣接する海峡に対して拡張的な規制管轄権を主張しています。',
                     'no': 3},
                   { 'en': 'Freedom-of-navigation advocates vigorously contend that customary international law '
                           'guarantees unhindered transit passage through international straits, irrespective of '
                           'regional environmental oversight.',
                     'ja': '航行の自由の支持者らは、地域の環境監視にかかわらず、国際慣習法によって国際海峡における妨げられない通過通航権が保障されていると猛烈に反論しています。',
                     'no': 4},
                   { 'en': 'The escalating geopolitical impasse demonstrates how anthropogenic climate shifts '
                           'destabilize established treaties, creating unprecedented flashpoints in international '
                           'public law.',
                     'ja': '深刻化する地政学的膠着状態は、人為的な気候変動がいかに確立された国際条約を不安定化させ、国際公法における前例のない火種を生み出しているかを如実に示しています。',
                     'no': 5}],
    'slug': 'arctic-sea-route-unclos',
    'source_attribution': 'The Times UK (Diplomatic Editor) / Nature Climate Change Research Letters',
    'source_name': 'The Times UK / Nature Climate Change (Oct 3, 2026)',
    'source_url': 'https://www.thetimes.co.uk/article/arctic-sea-route-unclos-sovereignty',
    'subhead': '地球温暖化が生んだ最短航路の商業化と航行の自由原則。海洋法秩序と安全保障の相克。',
    'syntax': [ { 'explanation': '文2の構文。コンマ＋現在分詞（bypassing...）が結果や付帯状況を表し、北極航路を選択したことによる利便性を簡潔に繋げています。',
                  'meaning': '〜を短縮し、それによって…を迂回する',
                  'phrase': 'abbreviates transit times ..., bypassing traditional chokepoints（分詞構文）'},
                { 'explanation': '文4の重要群前置詞。地域の環境規制（environmental '
                                 'oversight）の有無にかかわらず、国際慣習法上の航行自由が絶対であると主張する法律英語の定番表現です。',
                  'meaning': '〜に関係なく、〜を問わず（= regardless of）',
                  'phrase': 'irrespective of ~'}],
    'title': 'Melting Ice, Contested Waters: The Arctic Sea Route and UNCLOS Sovereignty Clashes',
    'vocab': [ { 'def': 'the process of deteriorating or being degraded to a lower quality or condition',
                 'ex': 'Environmental degradation accelerates biodiversity extinction in fragile biomes.',
                 'meaning': '劣化、衰退、分解、悪化',
                 'phonetic': '[ˌdeɡ.rəˈdeɪ.ʃən]',
                 'pos': '名詞',
                 'word': 'degradation'},
               { 'def': 'relating to or situated on the shore of the sea or a lake',
                 'ex': 'Littoral states claim maritime security rights over sovereign territorial waters.',
                 'meaning': '沿岸の、海岸の、沿岸国（名詞）',
                 'phonetic': '[ˈlɪt.ər.əl]',
                 'pos': '形容詞・名詞',
                 'word': 'littoral'},
               { 'def': 'the act of passing through or across a place',
                 'ex': 'The convention protects transit passage through critical international straits.',
                 'meaning': '通過、通航、輸送',
                 'phonetic': '[ˈtræn.zɪt]',
                 'pos': '名詞・動詞',
                 'word': 'transit'},
               { 'def': 'originating in human activity; chief causes of environmental change',
                 'ex': 'Anthropogenic greenhouse gas emissions drive unprecedented polar ice thaw.',
                 'meaning': '人為的な、人類の活動に起因する',
                 'phonetic': '[ˌæn.θrə.pəˈdʒen.ɪk]',
                 'pos': '形容詞',
                 'word': 'anthropogenic'},
               { 'def': 'a situation in which no progress is possible, especially because of disagreement',
                 'ex': 'Diplomatic negotiations reached a tense impasse over maritime boundary demarcation.',
                 'meaning': '行き詰まり、膠着状態、暗礁',
                 'phonetic': '[ˈæm.pɑːs]',
                 'pos': '名詞',
                 'word': 'impasse'}]},
  { 'category': 'culture',
    'category_label': 'CULTURE & CLASSICAL THOUGHT • 入試頻出テーマ',
    'dialogue': [ { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '2000年前のローマ皇帝マルクス・アウレリウスの『自省録』やストア派哲学が、今シリコンバレーの若者やSNS世代の間で大ブームになっているって本当ですか？'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': '世界的な現象なんだよ。今の私たちは、SNSの通知やいいねの数、先の見えない社会情勢など『自分ではコントロールできない情報』の荒波に24時間さらされて、心がすり減ってしまっているよね。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '分かります…スマホを見ているだけで誰かの意見やニュースに振り回されて、不安や焦りばかり募っちゃいます。'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'そこでストア哲学の核心である『制御の二分法』が救いになるんだ。『自分の力で変えられること（自分の行動や心の持ち方）』と『変えられないこと（他人の評価やアルゴリズム）』をきっぱり分けよう、という教えだね。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '『他人がどう反応するかは変えられないけれど、自分がスマホを置いて今やるべき勉強に集中することは自分で決められる』ということですね！'},
                  { 'name': 'Keita先生',
                    'role': '英語講師',
                    'speaker': '慶',
                    'text': 'その通り！古代の知恵が、最新の認知行動療法（CBT）とも一致しているんだ。早稲田や東大の現代思想・教養英語で『情報過多社会における自己の確立』として大注目の論点だよ。'},
                  { 'name': 'Nanami',
                    'role': 'アシスタント・大学生',
                    'speaker': '七',
                    'text': '受験勉強で焦りや不安に押しつぶされそうになったとき、お守りにしたい考え方ですね！'}],
    'factcheck': [ { 'body': '1950年代にアルバート・エリスが創始した論理情動行動療法（REBT）およびアーロン・ベックの認知行動療法（CBT）は、エピクテトスの『人間を苦しめるのは事象そのものではなく、その事象に対する人間の解釈である』という命題を治療プロトコルとして定式化したものです。近年のメタ分析でも、認知の再構成がうつやSNS不安を有意に軽減することが実証されています。',
                     'title': '臨床心理学におけるストア哲学の応用とエビデンス'}],
    'faq': [ { 'a': '日常会話で使われる『ストイック＝感情を殺して痛みに耐える』というイメージは誤解に近いものです。本来のストア派は、感情を抑圧するのではなく『理性的で客観的な判断によって、怒りや不安といった不合理な情動に振り回されないようにする』という極めて積極的で実践的な心のトレーニング（Mental '
                    'Fitness）です。',
               'q': 'ストア派の『ストイック（stoic）』という言葉は、日本語の『禁欲的・我慢強い』と同じ意味ですか？'},
             { 'a': 'エピクテトスは『元奴隷』であり、マルクス・アウレリウスは『ローマ帝国の最高権力者（皇帝）』でした。境遇が真逆の二人が、ともに同じストア派哲学を支えに逆境を乗り越えたという事実は、人間の尊厳や自律を論じる大学入試エッセイの格好の素材となっています。',
               'q': 'エピクテトスとマルクス・アウレリウスの対比が入試で好まれる理由は？'}],
    'headline_ja': 'アルゴリズム時代の不安に効く古代の処方箋：ストア派哲学の現代的復権',
    'pronunciation': [ {'meaning': '第2音節 [kɒt] に主アクセント。ダイチョトミーではない。', 'phrase': 'dichotomy → 「ダイコトミー」 [daɪˈkɒt.ə.mi]'},
                       {'meaning': '第3音節 [nɪm] に主アクセント。', 'phrase': 'equanimity → 「エクワニミティ」 [ˌek.wəˈnɪm.ə.ti]'}],
    'quiz': [ { 'correct_index': 0,
                'explanation': '【正解：A】<br>文2に <em>"the dichotomy of control: distinguishing what lies within our power '
                               'from what does not"</em> と定義されており、自分の力の及ぶもの（内的思考や反応）と及ばないもの（他人の言動や外的環境）を分ける姿勢を指します。',
                'options': [ '自分自身の意志で直接コントロールできる内面と、コントロールできない外部の事象を明確に区別すること。',
                             'すべての感情を完全に消去し、機械のように無痛・無感情で生活すること。',
                             '社会のすべての政治権力を二つの政党で平等に分割統治すること。',
                             'スマートフォンとパソコンの使用時間を毎日きっかり均等に分けること。'],
                'question': "文中のストア派哲学における核心原理 'the dichotomy of control（制御の二分法）' の説明として最も適切なものはどれですか。"},
              { 'correct_index': 0,
                'explanation': '【正解：A】<br>文4に <em>"risks promoting emotional suppression or passive resignation in the '
                               'face of structural systemic '
                               'injustices"</em>（構造的なシステム的不公正に直面した際に、感情の抑圧や受動的な諦めを助長する危険がある）と明記されています。',
                'options': [ '不当な社会構造や差別に直面した際に、それを変革しようとせず「受け入れよう」とする受動的な諦めを正当化してしまう危険。',
                             'ストア派の古典書籍が高額すぎて、一般市民が哲学を学べなくなる危険。',
                             '皇帝マルクス・アウレリウスを崇拝するあまり、君主制を復活させようとする政治運動が起きる危険。',
                             '認知行動療法（REBT）が医学的に無効であることが科学的に証明されたこと。'],
                'question': '文4において、ストア派を安易に単純化・商業化することに対する批判者の懸念として述べられているものはどれですか。'},
              { 'correct_index': 0,
                'explanation': '【正解：A】<br>equanimity は「心の平静、沈着」という意味の難関大頻出語彙で、同義語は A の composure（落ち着き、冷静さ）や serenity '
                               'です。B の hostility は「敵意」、C の extravagance は「浪費」、D の indecision は「優柔不断」です。',
                'options': ['composure', 'hostility', 'extravagance', 'indecision'],
                'question': '文中の \'equanimity\' と最も意味が近い単語はどれですか。<br><em>"...cultivating internal '
                            '<strong>equanimity</strong> amid relentless external volatility..."</em>'}],
    'related_links': [ { 'desc': '常時接続と孤独、創造性を育む退屈の価値を認知心理学で解説。',
                         'relation': '【常時接続社会への処方箋】',
                         'title': '公共空間でイヤホンを外す効用：失われた「物思い（白昼夢）」を取り戻す',
                         'url': '../../culture/headphones-in-public/index.html'},
                       { 'desc': '都市社会学における微小な交流と精神的レジリエンス。',
                         'relation': '【人間関係と主観的幸福感】',
                         'title': '偶然の出会いの心理学：見知らぬ人との会話が都市の幸福感を高める理由',
                         'url': '../../society/psychology-casual-encounters/index.html'}],
    'sentences': [ { 'en': 'In a hyper-connected civilization plagued by constant algorithmic notifications and social '
                           'anxiety, millions of young urbanites are turning toward the ancient Hellenistic teachings '
                           'of Stoicism.',
                     'ja': '絶え間ないアルゴリズムの通知と社会的孤立・不安に悩まされる過剰接続文明において、何百万もの都市の若者たちが古代ヘレニズム期のストア派の教えへと目を向けています。',
                     'no': 1},
                   { 'en': 'Popularized by Roman thinkers such as Epictetus and Emperor Marcus Aurelius, the '
                           'cornerstone of Stoic doctrine resides in the dichotomy of control: distinguishing what '
                           'lies within our power from what does not.',
                     'ja': 'エピクテトスや皇帝マルクス・アウレリウスといったローマの思想家によって普及したストア派教義の礎石は、「制御の二分法」——何が自分自身の力の及ぶ範囲にあり、何がそうでないかを峻別すること——にあります。',
                     'no': 2},
                   { 'en': 'Contemporary cognitive psychologists note that rational emotive behavior therapy directly '
                           'descends from this classical precept, helping modern individuals dismantle destructive '
                           'external validation loops.',
                     'ja': '現代の認知心理学者らは、論理情動行動療法（REBT）がこの古典的な教えを直接受け継いでおり、現代人が破壊的な外部からの承認欲求のループを解体する手助けをしていると指摘しています。',
                     'no': 3},
                   { 'en': 'Critics caution that an oversimplified, commercialized rendition of Stoicism risks '
                           'promoting emotional suppression or passive resignation in the face of structural systemic '
                           'injustices.',
                     'ja': '批判者らは、ストア派を過度に単純化・商業化した解釈は、構造的な社会の不公正に直面した際に感情の抑圧や受動的な諦めを助長する危険があると警告しています。',
                     'no': 4},
                   { 'en': 'Nevertheless, cultivating internal equanimity amid relentless external volatility remains '
                           'an indispensable psychological virtue for navigating our turbulent informational '
                           'landscape.',
                     'ja': 'それにもかかわらず、容赦ない外部の不安定さの中で内面の平静（平静心）を培うことは、激動の情報社会を航海するための不可欠な精神的徳目であり続けています。',
                     'no': 5}],
    'slug': 'stoic-philosophy-digital-age',
    'source_attribution': 'TIME Ideas Essay / The Conversation (Philosophy & Cognitive Science)',
    'source_name': 'TIME Magazine / The Conversation (Oct 2, 2026)',
    'source_url': 'https://time.com/stoicism-algorithmic-anxiety-modern-life',
    'subhead': 'エピクテトスとマルクス・アウレリウスが説いた「制御の二分法」。常時接続社会を生き抜く精神の強靭さ。',
    'syntax': [ { 'explanation': '文2の構文。直前の the dichotomy of control（制御の二分法）の内容を、コロンの後で分詞構文を用いて「自分の力の及ぶもの（within our '
                                 'power）と及ばないもの」の峻別として平易かつ厳密に言い換えています。',
                  'meaning': 'AとBを区別すること',
                  'phrase': 'distinguishing A from B（分詞構文による同格解説）'},
                { 'explanation': '文5の骨格構文。動名詞句 `cultivating internal equanimity` が主語（S）、`remains` が動詞（V）、`an '
                                 'indispensable virtue` が補語（C）の第2文型です。',
                  'meaning': 'Bの中でAを育むことは依然としてCである',
                  'phrase': 'cultivating A amid B remains C（動名詞主語＋前置詞句＋本動詞）'}],
    'title': 'Ancient Antidotes to Algorithmic Anxiety: The Modern Renaissance of Stoic Philosophy',
    'vocab': [ { 'def': 'an important quality or feature on which a particular thing depends or is based',
                 'ex': 'Critical thinking is the cornerstone of academic university education.',
                 'meaning': '礎石、基礎、土台',
                 'phonetic': '[ˈkɔː.nə.stəʊn]',
                 'pos': '名詞',
                 'word': 'cornerstone'},
               { 'def': 'a division or contrast between two things that are represented as being entirely different',
                 'ex': 'The classic philosophical dichotomy between mind and body remains hotly debated.',
                 'meaning': '二分法、両極端の分裂',
                 'phonetic': '[daɪˈkɒt.ə.mi]',
                 'pos': '名詞',
                 'word': 'dichotomy'},
               { 'def': 'a general rule intended to regulate behavior or thought',
                 'ex': 'Ancient ethical precepts guide human morality across cultures.',
                 'meaning': '指針、教え、規範、戒め',
                 'phonetic': '[ˈpriː.sept]',
                 'pos': '名詞',
                 'word': 'precept'},
               { 'def': 'the acceptance of something undesirable but inevitable; giving up office',
                 'ex': 'He greeted the unfortunate news with quiet, stoic resignation.',
                 'meaning': '諦め、受忍、辞職',
                 'phonetic': '[ˌrez.ɪɡˈneɪ.ʃən]',
                 'pos': '名詞',
                 'word': 'resignation'},
               { 'def': 'mental calmness, composure, and evenness of temper, especially in a difficult situation',
                 'ex': 'The seasoned surgeon maintained remarkable equanimity during the crisis.',
                 'meaning': '心の平静、沈着、平穏',
                 'phonetic': '[ˌek.wəˈnɪm.ə.ti]',
                 'pos': '名詞',
                 'word': 'equanimity'}]}]

DAILY_MAX_UPDATE = 30  # 1日あたりの最大追加・更新記事数（アーカイブ総ページ数に上限はありません）

import os
import sys
_curr_dir = os.path.dirname(os.path.abspath(__file__))
if _curr_dir not in sys.path:
    sys.path.insert(0, _curr_dir)

try:
    from senior_articles_batch_ingest import SENIOR_ARTICLES_INGESTED
    _existing_slugs = {a.get("slug") for a in ARTICLES}
    if "headphones-in-public" not in _existing_slugs:
        ARTICLES.insert(0, {
            "slug": "headphones-in-public",
            "category": "culture",
            "category_label": "COGNITIVE PSYCHOLOGY & CULTURE • 認知心理学",
            "title": "The Case Against Wearing Headphones in Public: Reclaiming the Power of Reverie",
            "headline_ja": "公共空間でイヤホンを外す効用：失われた「物思い（白昼夢）」を取り戻す",
            "subhead": "米週刊誌TIME掲載のエッセイ。常時接続と孤独、創造性を育む退屈の価値を認知心理学で徹底解説。",
            "source_name": "TIME Magazine (Oct 5, 2026 / Meehika Barua)",
            "source_url": "https://time.com/article/2026/10/05/the-case-against-wearing-headphones-in-public/",
            "source_attribution": "米週刊誌TIMEのエッセイを元に構成した学術英語教材です。",
            "image": "https://static.time.com/v3/assets/bltea6093859af6183b/blt96d6f358ea9d50b0/6abfba6215869b08e9e95a32/headphones.jpg?branch=production&width=1200&quality=80&auto=webp",
            "sentences": [
                {"no": 1, "en": "In an essay for TIME, journalist Meehika Barua argues that our habitual use of headphones in public is quietly diminishing our engagement with the world.", "ja": "米週刊誌TIMEに寄せたエッセイの中で、ジャーナリストのミーヒカ・バルア氏は、私たちが公共の場でイヤホンを日常的に使い続けることが、周囲の世界と深く関わり合う機会を密かに奪っているのではないかと問題提起しています。"},
                {"no": 2, "en": "During her daily commute in London, Barua decided to ditch her wireless earbuds and immediately noticed a profound shift in her awareness.", "ja": "ロンドンでの日々の通勤中、バルア氏は愛用していたワイヤレスイヤホンを外してみることにしました。すると即座に、自分を取り巻く世界に対する意識に深遠な変化が生じていることに気づいたのです。"},
                {"no": 3, "en": "According to recent research by Ofcom, 93 percent of U.K. adults listen to some form of audio weekly, filling nearly every quiet lull of the day.", "ja": "英国の通信庁（Ofcom）の最新調査によると、英国内の成人の93パーセントが毎週何らかの音声メディアを聴取しており、1日のうちのわずかな静けさや空白時間（lull）さえも音で埋め尽くされています。"},
                {"no": 4, "en": "Psychologists warn that constant auditory stimulation deprives the human mind of reverie, the unintentional daydreaming essential for creative thought.", "ja": "しかし心理学者らは、絶え間ない聴覚的刺激に晒され続けることで、人間の精神から創造的思考に不可欠な「物思い（reverie）」——すなわち、何の目的も持たずに思考を漂わせる白昼夢の時間——が奪われてしまうと警鐘を鳴らしています。"},
                {"no": 5, "en": "Furthermore, studies indicate that people routinely underestimate the emotional benefits of spontaneous, everyday interactions with strangers.", "ja": "さらに複数の社会心理学研究は、公共の場で見知らぬ他者と交わす偶発的でささやかな触れ合いがもたらす心の充足感を、人々が過小評価しがちであることを浮き彫りにしています。"}
            ],
            "vocabulary": [
                {"word": "reverie", "phonetic": "[ˈrev.ər.i]", "pos": "名詞", "meaning": "白昼夢、物思い", "def": "a state of being pleasantly lost in one's thoughts; a daydream", "ex": "Walking in silence allowed moments of creative reverie."},
                {"word": "diminish", "phonetic": "[dɪˈmɪn.ɪʃ]", "pos": "動詞", "meaning": "減少させる、衰えさせる", "def": "make or become less; reduce in size or importance", "ex": "Constant noise diminishes our focus on surroundings."},
                {"word": "spontaneous", "phonetic": "[spɒnˈteɪ.ni.əs]", "pos": "形容詞", "meaning": "自発的な、偶発の", "def": "performed or occurring as a result of a sudden impulse without premeditation", "ex": "Spontaneous conversations often brighten one's day."}
            ],
            "syntax": [
                {"phrase": "deprives the human mind of reverie", "meaning": "人間の精神から物思いの時間を奪う（deprive A of B）", "explanation": "「deprive A of B」は大学入試で最頻出の『分離・剥奪のof』構文です。rob A of B, clear A of B などと同様に、AからBを奪い去るニュアンスを持ちます。"},
                {"phrase": "filling nearly every quiet lull of the day", "meaning": "1日のほぼすべての静けさの合間を埋め尽くしながら（分詞構文）", "explanation": "現在分詞（filling）による付帯状況の分詞構文です。lull は「一時的な静けさ・活動の合間」を意味する重要学術語彙です。"}
            ],
            "dialogue": [
                {"speaker": "七", "name": "Nanami", "role": "アシスタント・大学生", "text": "Keita先生、電車の中でも街中でも、みんなイヤホンをしてますよね。私も通学中は音楽を手放せません！"},
                {"speaker": "慶", "name": "Keita先生", "role": "英語講師", "text": "便利だし自分の世界に入れるよね。でもTIME誌の筆者は、その習慣が創造性や偶発的な出会いを奪っていると警告しているんだ。"},
                {"speaker": "七", "name": "Nanami", "role": "アシスタント・大学生", "text": "それが本文に出てくる『reverie（白昼夢・物思い）』なんですね。"},
                {"speaker": "慶", "name": "Keita先生", "role": "英語講師", "text": "その通り！何も聴かない余白の時間こそが、脳のひらめきを育むんだよ。"}
            ],
            "quiz": [
                {"question": "According to the passage, what does constant audio stimulation deprive people of?", "options": ["Physical energy and stamina", "Reverie, the daydreaming vital for creative thought", "The ability to speak multiple languages", "Digital music streaming discounts"], "correct_index": 1, "explanation": "心理学者は、絶え間ない聴覚刺激が創造性に必要な「物思い（reverie）」を奪うと警告しています。"},
                {"question": "What did Meehika Barua notice after ditching her earbuds in London?", "options": ["She felt significantly more tired.", "A profound shift in her awareness of the world.", "Public transport was free of charge.", "Her smartphone battery drained faster."], "correct_index": 1, "explanation": "イヤホンを外した直後、自らを取り巻く世界に対する意識に深遠な変化が生じたと述べています。"},
                {"question": "What do studies indicate that people routinely underestimate?", "options": ["The cost of monthly mobile data", "The emotional benefits of spontaneous interactions with strangers", "The distance between train stations", "The volume levels of British accents"], "correct_index": 1, "explanation": "見知らぬ他者との偶発的でささやかな触れ合いがもたらす情緒的利益を過小評価しがちであると述べられています。"}
            ]
        })
        _existing_slugs.add("headphones-in-public")
    for _art in SENIOR_ARTICLES_INGESTED:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
    from batch6_articles_data import BATCH6_SENIOR
    for _art in BATCH6_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
    from batch7_articles_data import BATCH7_SENIOR
    for _art in BATCH7_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
    from batch8_articles_data import BATCH8_SENIOR
    for _art in BATCH8_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
    from batch9_articles_data import BATCH9_SENIOR
    for _art in BATCH9_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
    from batch10_articles_data import BATCH10_SENIOR
    for _art in BATCH10_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
    from batch11_articles_data import BATCH11_SENIOR
    for _art in BATCH11_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
    from batch12_articles_data import BATCH12_SENIOR
    for _art in BATCH12_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
    from batch13_articles_data import BATCH13_SENIOR
    for _art in BATCH13_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
    from batch14_articles_data import BATCH14_SENIOR
    for _art in BATCH14_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
    from batch15_articles_data import BATCH15_SENIOR
    for _art in BATCH15_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
    from batch16_articles_data import BATCH16_SENIOR
    for _art in BATCH16_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
    from batch17_articles_data import BATCH17_SENIOR
    for _art in BATCH17_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch18_articles_data import BATCH18_SENIOR
    for _art in BATCH18_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch19_articles_data import BATCH19_SENIOR
    for _art in BATCH19_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch20_articles_data import BATCH20_SENIOR
    for _art in BATCH20_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch21_articles_data import BATCH21_SENIOR
    for _art in BATCH21_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch22_articles_data import BATCH22_SENIOR
    for _art in BATCH22_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch23_articles_data import BATCH23_SENIOR
    for _art in BATCH23_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch24_articles_data import BATCH24_SENIOR
    for _art in BATCH24_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch25_articles_data import BATCH25_SENIOR
    for _art in BATCH25_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch26_articles_data import BATCH26_SENIOR
    for _art in BATCH26_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch27_articles_data import BATCH27_SENIOR
    for _art in BATCH27_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch28_articles_data import BATCH28_SENIOR
    for _art in BATCH28_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch29_articles_data import BATCH29_SENIOR
    for _art in BATCH29_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch30_articles_data import BATCH30_SENIOR
    for _art in BATCH30_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch31_articles_data import BATCH31_SENIOR
    for _art in BATCH31_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch32_articles_data import BATCH32_SENIOR
    for _art in BATCH32_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch33_articles_data import BATCH33_SENIOR
    for _art in BATCH33_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch34_articles_data import BATCH34_SENIOR
    for _art in BATCH34_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch35_articles_data import BATCH35_SENIOR
    for _art in BATCH35_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

try:
    from batch36_articles_data import BATCH36_SENIOR
    for _art in BATCH36_SENIOR:
        if _art.get("slug") not in _existing_slugs:
            ARTICLES.append(_art)
            _existing_slugs.add(_art.get("slug"))
except ImportError:
    pass

for _batch_mod, _batch_var in [
    ("batch37_articles_data", "BATCH37_SENIOR"),
    ("batch38_articles_data", "BATCH38_SENIOR"),
    ("batch39_articles_data", "BATCH39_SENIOR"),
    ("batch40_articles_data", "BATCH40_SENIOR"),
    ("batch41_articles_data", "BATCH41_SENIOR"),
    ("batch42_articles_data", "BATCH42_SENIOR"),
    ("batch43_articles_data", "BATCH43_SENIOR"),
    ("batch44_articles_data", "BATCH44_SENIOR"),
    ("batch45_articles_data", "BATCH45_SENIOR"),
    ("batch46_articles_data", "BATCH46_SENIOR"),
    ("batch47_articles_data", "BATCH47_SENIOR"),
    ("batch48_articles_data", "BATCH48_SENIOR"),
    ("batch49_articles_data", "BATCH49_SENIOR"),
    ("batch50_articles_data", "BATCH50_SENIOR"),
    ("batch51_articles_data", "BATCH51_SENIOR"),
    ("batch52_articles_data", "BATCH52_SENIOR"),
    ("batch53_articles_data", "BATCH53_SENIOR"),
    ("batch54_articles_data", "BATCH54_SENIOR"),
    ("batch55_articles_data", "BATCH55_SENIOR"),
    ("batch56_articles_data", "BATCH56_SENIOR"),
    ("batch57_articles_data", "BATCH57_SENIOR"),
    ("batch58_articles_data", "BATCH58_SENIOR"),
    ("batch59_articles_data", "BATCH59_SENIOR"),
    ("batch60_articles_data", "BATCH60_SENIOR"),
    ("batch61_articles_data", "BATCH61_SENIOR"),
    ("batch62_articles_data", "BATCH62_SENIOR"),
    ("batch63_articles_data", "BATCH63_SENIOR"),
    ("batch64_articles_data", "BATCH64_SENIOR"),
    ("batch65_articles_data", "BATCH65_SENIOR"),
    ("batch66_articles_data", "BATCH66_SENIOR"),
    ("batch67_articles_data", "BATCH67_SENIOR"),
    ("batch68_articles_data", "BATCH68_SENIOR"),
    ("batch69_articles_data", "BATCH69_SENIOR"),
    ("batch70_articles_data", "BATCH70_SENIOR"),
    ("batch71_articles_data", "BATCH71_SENIOR"),
]:
    try:
        _mod = __import__(_batch_mod)
        for _art in getattr(_mod, _batch_var, []):
            if _art.get("slug") not in _existing_slugs:
                ARTICLES.append(_art)
                _existing_slugs.add(_art.get("slug"))
    except ImportError:
        pass

_DATE_MAP = {
    "soai-reaction-nobel-chemistry": "2026-10-10",
    "regulatory-t-cells-nobel-breakthrough": "2026-10-10",
    "smart-glasses-ai-privacy": "2026-10-09",
    "japan-semiconductor-revival-rapidus": "2026-10-09",
    "digital-school-backpack-reform": "2026-10-09",
    "esports-highschool-education": "2026-10-09",
    "global-plastics-treaty-negotiations": "2026-10-09",
    "cashless-society-local-bus-crisis": "2026-10-09",
    "perovskite-solar-cells-commercialization": "2026-10-09",
    "space-debris-corporate-liability": "2026-10-09",
    "handwriting-cognitive-benefits": "2026-10-09",
    "remote-work-suburban-revitalization": "2026-10-09",
    "ai-music-copyright-royalties": "2026-10-09",
    "ai-energy-nuclear-data-centers": "2026-10-09",
    "headphones-in-public": "2026-10-06",
    "psychology-casual-encounters": "2026-10-06",
    "critical-minerals-geopolitics": "2026-10-06",
    "air-defence-shield": "2026-10-05",
    "royal-security-judicial-review": "2026-10-05",
    "clarkson-business-red-tape": "2026-10-05",
    "colorectal-cancer-under-50s": "2026-10-04",
    "mediterranean-marine-heatwaves": "2026-10-04",
    "ai-pediatric-diagnosis-consent": "2026-10-03",
    "generative-ai-paleontology": "2026-10-03",
    "arctic-sea-route-unclos": "2026-10-03",
    "inheritance-tax-reform-debate": "2026-10-02",
    "stoic-philosophy-digital-age": "2026-10-02",
    "jeffrey-archer-obituary": "2026-10-01",
    "raf-fairford-bomber-redeployment": "2026-10-01"
}
for _a in ARTICLES:
    _slug = _a.get("slug")
    if _slug in _DATE_MAP:
        _a["date"] = _DATE_MAP[_slug]
        _a["pub_date"] = _DATE_MAP[_slug]
    elif not _a.get("pub_date") and _a.get("date"):
        _a["pub_date"] = _a.get("date")

