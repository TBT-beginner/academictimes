# -*- coding: utf-8 -*-
"""
Generates news_portal/js/portal-data.js
Contains all 57 Senior Academic Times articles, dynamic daily edition configurations, and media literacy resources.
"""

import os
import sys
import json
import re

PORTAL_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
JS_DIR = os.path.join(PORTAL_DIR, "js")
os.makedirs(JS_DIR, exist_ok=True)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from articles_data import ARTICLES

MEDIA_RESOURCES = [
  {
    "key": "time",
    "name": "TIME Magazine (米国・オピニオン週刊誌)",
    "country": "USA",
    "founded": "1923年",
    "stance": "教養・分析・中道リベラル",
    "examSignificance": "早慶・上智・東大など難関大入試長文で過去30年間最頻出。感情論を排し、認知心理学や統計データに基づいた論証型エッセイの最高峰。",
    "whyHighSchoolersMustKnow": "ニュースに興味がない高校生でも、TIME誌の『日常の当たり前を疑うエッセイ』を読むだけで、自由英作文や小論文で問われる論理構成（主張→具体例→反論の考慮）が自然と身につきます。",
    "sampleTopics": "デジタル社会の孤独、退屈と創造性、労働観の変容、宇宙探査の意義",
    "badge": "頻出度: Sランク（文理共通）"
  },
  {
    "key": "the-times",
    "name": "The Times (英国・本格高級日刊紙)",
    "country": "UK",
    "founded": "1785年",
    "stance": "伝統的保守・格調高い言論",
    "examSignificance": "世界標準フォント『Times New Roman』の発祥元。英国議会政治、法制度、司法判断の最高権威。東大・京大・一橋の要約・下線部和訳の定番出典。",
    "whyHighSchoolersMustKnow": "簡潔で引き締まった格調高い文体（The Times Style）は、文法的に厳密な複文（倒置・同格・分詞構文）の宝庫。正確な英文解釈力を鍛えるのに最適です。",
    "sampleTopics": "国家安全保障、司法審査、王室・憲法制度、大英帝国の歴史的検証",
    "badge": "頻出度: Sランク（難関国公立2次）"
  },
  {
    "key": "the-guardian",
    "name": "The Guardian (英国・国際的リベラル高級紙)",
    "country": "UK",
    "founded": "1821年",
    "stance": "中道リベラル・環境・調査報道",
    "examSignificance": "世界で最も読まれるオンライン高級紙の一つ。環境問題、人権、AI倫理、社会的不平等など『現代の重要課題』を最も深く追究するメディア。",
    "whyHighSchoolersMustKnow": "全記事が完全無料公開されているため、高校生の独習に最適。現代社会・倫理の教科書に載っているようなテーマの最前線を生きた英語で学べます。",
    "sampleTopics": "気候変動、AI診断と親の同意、貧困と教育格差、監視資本主義批判",
    "badge": "頻出度: Sランク（自由英作文・小論文直結）"
  },
  {
    "key": "nature",
    "name": "Nature & Nature Medicine (国際総合科学学術誌)",
    "country": "UK / Global",
    "founded": "1869年",
    "stance": "厳格な査読制・自然科学最高峰",
    "examSignificance": "医学部・東工大・京大理系などの超難関長文で毎年必ず出題。最新の疫学、がん研究、気候変動データを客観的に論じる専門英語。",
    "whyHighSchoolersMustKnow": "科学論文特有の論理展開（Background → Hypothesis → Method → Result → Discussion）を高校生のうちに掴むことで、共通テストの図表問題も一瞬で解けるようになります。",
    "sampleTopics": "若年性がん急増の疫学、マイクロプラスチック、腸内細菌叢、ゲノム編集",
    "badge": "頻出度: 特Aランク（医学部・難関理系）"
  },
  {
    "key": "science-mag",
    "name": "Science (全米科学振興協会・世界的学術誌)",
    "country": "USA",
    "founded": "1880年（トーマス・エジソンが創刊支援）",
    "stance": "先端科学総合・文理融合",
    "examSignificance": "Natureと双璧をなす世界最高峰の学術誌。計算生物学、生成AIを用いた進化の解明、量子力学など文理融合の学際的テーマに強い。",
    "whyHighSchoolersMustKnow": "AIを使って絶滅動物の歩き方を再現するなど、知的好奇心を刺激する最先端の研究を英語で知ることで、大学で何を学びたいかの探究学習に繋がります。",
    "sampleTopics": "AI古生物学、計算生物学、超電導、気候モデリング",
    "badge": "頻出度: 特Aランク（理系・情報系・総合型）"
  },
  {
    "key": "ft",
    "name": "Financial Times (英国・国際経済政治高級紙)",
    "country": "UK / Global",
    "founded": "1888年（サーモンピンクの紙面が象徴）",
    "stance": "自由市場・グローバル資本主義・政策精査",
    "examSignificance": "慶應経済・法、一橋大、東大文系で圧倒的信頼を誇る出典。防衛予算の使途、国際サプライチェーン、金融政策を冷静に数字で検証。",
    "whyHighSchoolersMustKnow": "感情論になりがちな政治・社会問題を『財政・コスト・費用対効果』の視点で冷徹に捉える思考法が養われ、慶應小論文の合格レベルに直結します。",
    "sampleTopics": "防衛調達の透明性、重要鉱物の囲い込み、エネルギー転換のコスト、中央銀行デジタル通貨",
    "badge": "頻出度: Sランク（難関社会科学系）"
  },
  {
    "key": "reuters",
    "name": "Reuters (世界最大級の国際総合通信社)",
    "country": "UK / Global",
    "founded": "1851年",
    "stance": "完全中立・客観報道・速報性",
    "examSignificance": "記者の主観や形容詞を極力排除し、事実（Fact）のみを正確に伝える最高峰の通信社英語。共通テストや国公立2次の事実把握問題の基礎。",
    "whyHighSchoolersMustKnow": "世界中のニュースの『大元の一次情報』がどう書かれているかを知ることで、ネット上のフェイクニュースや偏向報道に惑わされないメディアリテラシーが身につきます。",
    "sampleTopics": "米軍爆撃機再配置、地中海深海熱波、国連気候サミット、サプライチェーン速報",
    "badge": "客観性: 世界基準（ファクトチェック必須）"
  },
  {
    "key": "jiji",
    "name": "Jiji Press (時事通信社・国内総合通信社)",
    "country": "Japan",
    "founded": "1945年",
    "stance": "国政・行政・金融・経済安全保障のファクト重視",
    "examSignificance": "日本政府・経産省の政策決定、ラピダス半導体プロジェクト、最高裁判所判例など、日本の最重要国策を正確な一次情報として発信。",
    "whyHighSchoolersMustKnow": "国内で起きている重要国策や法改正を世界水準の英語でどう発信・表現するかを学ぶことで、日本の課題をグローバルな視点から客観的に論じる力が身につきます。",
    "sampleTopics": "ラピダス2nm半導体支援、楽譜ネット無断複製最高裁判決、プラ条約、日米地位協定",
    "badge": "信頼性: 国内一次報道の最高峰"
  },
  {
    "key": "yahoo",
    "name": "Yahoo! News Japan (国内最大級ニュースポータル・特集報道)",
    "country": "Japan",
    "founded": "1996年",
    "stance": "生活者目線・教育・社会課題・徹底深層取材",
    "examSignificance": "ランドセルの過重負担問題、地方路線バスの完全キャッシュレス化と高齢者移動権など、市民生活の最前線で起きているリアルな構造矛盾を掘り下げる特集記事群。",
    "whyHighSchoolersMustKnow": "自分たちの学校生活や身近な地域の困りごとが、そのまま大学入試の社会問題（公共・現代社会）の論述テーマになります。日常の違和感を英語で言語化する最高の素材です。",
    "sampleTopics": "小学生ランドセル10kg問題とデジタル教科書、地方路線バスの維持とキャッシュレス化、郊外サテライト移住",
    "badge": "身近度: Aランク（現代社会・身近な課題）"
  },
  {
    "key": "getnews",
    "name": "GetNews Japan (ガジェット通信・先端カルチャー)",
    "country": "Japan",
    "founded": "2008年",
    "stance": "デジタルカルチャー・先端ガジェット・ゲーム・ネット世論",
    "examSignificance": "AIスマートグラスによる常時録画と公衆プライバシー、高校eスポーツ部活の教育的妥当性など、デジタルネイティブ世代が直面する先端テクノロジーと倫理のフロンティアを速報。",
    "whyHighSchoolersMustKnow": "最新のスマートデバイスやゲーム、SNSカルチャーをただ消費するだけでなく、『テクノロジーの進化が社会のルールや人間の尊厳をどう変えるか』を批判的に考える視点が得られます。",
    "sampleTopics": "AIスマートグラスのプライバシー、高校eスポーツ部活動の教育的価値、生成AI音楽と著作権",
    "badge": "先端性: Sランク（情報社会・テクノロジー倫理）"
  }
]

def detect_media_key(art):
    src_url = art.get("source_url", "").lower()
    slug = art.get("slug", "")
    if "jiji" in src_url:
        return "jiji"
    elif "yahoo" in src_url:
        return "yahoo"
    elif "getnews" in src_url:
        return "getnews"
    elif "nature" in src_url or "science" in src_url:
        return "nature"
    elif "guardian" in src_url:
        return "the-guardian"
    elif "ft.com" in src_url:
        return "ft"
    elif "reuters" in src_url:
        return "reuters"
    elif "time" in src_url:
        return "time"
    elif "thetimes" in src_url or "telegraph" in src_url:
        return "the-times"
    return "all"

def build_portal_data():
    articles_list = []
    
    # Stock photo images by category for visual richness
    cat_images = {
        "science": "https://images.unsplash.com/photo-1507668077129-56e32842fceb?w=1000&auto=format&fit=crop&q=80",
        "society": "https://images.unsplash.com/photo-1522071820081-009f0129c71c?w=1000&auto=format&fit=crop&q=80",
        "world": "https://images.unsplash.com/photo-1526304640581-d334cdbbf45e?w=1000&auto=format&fit=crop&q=80",
        "law": "https://images.unsplash.com/photo-1589829545856-d10d557cf95f?w=1000&auto=format&fit=crop&q=80",
        "culture": "https://images.unsplash.com/photo-1457369804613-52c61a468e7d?w=1000&auto=format&fit=crop&q=80",
        "entertainment": "https://images.unsplash.com/photo-1511512578047-dfb367046420?w=1000&auto=format&fit=crop&q=80"
    }
    
    for art in ARTICLES:
        slug = art["slug"]
        cat = art["category"]
        date_str = art.get("date", "2026-10-10")
        media_key = detect_media_key(art)
        img = art.get("image") or cat_images.get(cat, "https://images.unsplash.com/photo-1504711434969-e33886168f5c?w=1000&auto=format&fit=crop&q=80")
        
        # Lead snippet
        lead_snippet = art.get("lead_snippet", "")
        if not lead_snippet:
            lead_snippet = art.get("subhead", "")
            
        articles_list.append({
            "slug": slug,
            "category": cat,
            "category_label": art.get("category_label", cat.upper()),
            "date": date_str,
            "title": art["title"],
            "headline_ja": art["headline_ja"],
            "subhead": art["subhead"],
            "lead_snippet": lead_snippet,
            "source_name": art["source_name"],
            "source_media_key": media_key,
            "source_url": art["source_url"],
            "path": f"{cat}/{slug}/index.html",
            "image": img
        })

    # Group by date
    oct10_slugs = [a["slug"] for a in ARTICLES if a.get("date") == "2026-10-10"]
    editions_dict = {
        "2026-12-17": {
            "dateStr": "Thursday December 17 2026",
            "editionLabel": "2026年12月17日 (木) 号 【本日・最新・全12記事】",
            "tagline": "特集：米中G20閉幕とAI安全規制の行方・欧州自然保護区の山火事リスク倍増・熱波とゼブラフィッシュの生殖危機・テスコのドローン宅配試験・英宅配大手エブリ詐欺捜査",
            "topLeadSlug": "trump-xi-g20-ai-guardrails-dec17",
            "subLeadSlugs": [
                "europe-protected-areas-wildfire-dec17",
                "zebrafish-climate-male-fertility-dec17",
                "evri-fraud-investigation-drivers-dec17"
            ],
            "leftDispatches": [
                "tesco-drone-grocery-delivery-dec17",
                "musk-x-hate-speech-congress-dec17",
                "fleming-england-south-africa-test-dec17",
                "mels-drive-in-landmark-dec17"
            ],
            "rightDigestSlugs": [
                "magicians-nephew-meryl-streep-aslan-dec17",
                "fontaines-dc-dopamine-chamber-dec17",
                "best-tv-2026-small-prophets-dec17",
                "liverpool-bournemouth-carabao-cup-dec17"
            ]
        },
        "2026-12-16": {
            "dateStr": "Wednesday December 16 2026",
            "editionLabel": "2026年12月16日 (水) 号 【全12記事・アーカイブ】",
            "tagline": "特集：英バーナム首相が銀行へのサイバー攻撃危機を警告・米4州がAI大手提訴・英食料供給網寸断への政府対策不在・英インフレ3.6%横ばい・ドーセットのジュラ紀化石保護",
            "topLeadSlug": "uk-bank-cyber-warning-dec16",
            "subLeadSlugs": [
                "us-states-sue-ai-giants-dec16",
                "uk-food-supply-disruption-warning-dec16",
                "uk-un-report-sudan-war-dec16"
            ],
            "leftDispatches": [
                "fca-compensation-scheme-cancelled-dec16",
                "uk-inflation-holds-steady-dec16",
                "uk-coastguard-chief-resigns-dec16",
                "rare-jurassic-fossils-saved-dec16"
            ],
            "rightDigestSlugs": [
                "box-office-rules-rewritten-dec16",
                "anne-serre-novel-review-dec16",
                "holiday-film-house-swap-dec16",
                "twickenham-stadium-concerts-approval-dec16"
            ]
        },
        "2026-12-15": {
            "dateStr": "Tuesday December 15 2026",
            "editionLabel": "2026年12月15日 (火) 号 【全12記事・アーカイブ】",
            "tagline": "特集：欧州初の有人宇宙飛行計画へ・英バーナム氏のAI公共サービス10年計画・ミャンマー裁判と独の国際司法対立・英EV目標引き下げ巡る衝突・ブリストル大マイクロ資格初卒業式",
            "topLeadSlug": "europe-independent-space-power-dec15",
            "subLeadSlugs": [
                "burnham-ai-public-services-dec15",
                "myanmar-icj-germany-arms-dec15",
                "scotland-opposes-ev-target-cut-dec15"
            ],
            "leftDispatches": [
                "private-cannabis-prescriptions-uk-dec15",
                "bristol-micro-qualification-graduates-dec15",
                "kenya-political-gangs-tiktok-dec15",
                "starwatch-venus-pre-dawn-dec15"
            ],
            "rightDigestSlugs": [
                "no-great-christmas-films-dec15",
                "mariah-carey-christmas-classic-dec15",
                "patrick-cottrell-hermit-review-dec15",
                "charli-xcx-best-albums-2026-dec15"
            ]
        },
        "2026-12-14": {
            "dateStr": "Monday December 14 2026",
            "editionLabel": "2026年12月14日 (月) 号 【全12記事・アーカイブ】",
            "tagline": "特集：スーダン内戦の飢餓兵器化に英閣僚が非難・英中銀2か月連続利上げ見通し・Nvidia半導体輸出問題で米商務長官追及・アマゾン住民消防団の気候戦争・英企業連続サイバー攻撃",
            "topLeadSlug": "sudan-war-hunger-weapon-dec14",
            "subLeadSlugs": [
                "bank-of-england-rate-hike-dec14",
                "nvidia-chips-lutnick-scrutiny-dec14",
                "amazon-volunteer-fire-brigade-dec14"
            ],
            "leftDispatches": [
                "uk-firms-cyber-attacks-dec14",
                "palestine-action-terrorism-appeal-dec14",
                "derby-students-debt-futures-dec14",
                "retailers-real-ostrich-feathers-dec14"
            ],
            "rightDigestSlugs": [
                "mosquitoes-festival-beer-study-dec14",
                "aston-martin-ondas-deal-ended-dec14",
                "jane-austen-minor-characters-dec14",
                "basquiat-documentary-film-review-dec14"
            ]
        },
        "2026-12-13": {
            "dateStr": "Sunday December 13 2026",
            "editionLabel": "2026年12月13日 (日) 号 【全12記事・アーカイブ】",
            "tagline": "特集：中国支配に挑む欧州ビタミン産業・英ゼロ時間契約禁止を巡る労使対立・脱成長論と経済成長の行方・米民主党2028年大会フィラデルフィア開催・偽アプリ詐欺の脅威",
            "topLeadSlug": "vitamin-valley-europe-china-supply-dec13",
            "subLeadSlugs": [
                "uk-unions-cbi-zero-hours-ban-dec13",
                "economic-growth-progressive-politics-dec13",
                "philadelphia-2028-democratic-convention-dec13"
            ],
            "leftDispatches": [
                "fake-mobile-apps-google-play-scam-dec13",
                "louisiana-house-midterm-runoffs-dec13",
                "nobel-laureate-anne-carson-literature-dec13",
                "whitney-museum-desktop-internet-art-dec13"
            ],
            "rightDigestSlugs": [
                "michael-sheen-welsh-national-theatre-dec13",
                "harry-kane-bbc-spoty-2026-dec13",
                "arsenal-lead-man-city-chelsea-draw-dec13",
                "crystal-palace-man-utd-relegation-dec13"
            ]
        },
        "2026-12-12": {
            "dateStr": "Saturday December 12 2026",
            "editionLabel": "2026年12月12日 (土) 号 【全12記事・アーカイブ】",
            "tagline": "特集：Nvidiaジェンスン・フアン氏巡る対中調査の波紋・記録的豪雨でデスバレーに古代湖復活・英ハチ殺傷農薬の密室承認疑惑・ナノ分子の極小クリスマスツリー・少年司法の議論",
            "topLeadSlug": "nvidia-jensen-huang-china-inquiry-dec12",
            "subLeadSlugs": [
                "death-valley-lake-manly-dec12",
                "uk-bee-pesticides-secrecy-dec12",
                "uae-un-sudan-arms-inquiry-dec12"
            ],
            "leftDispatches": [
                "tiniest-molecular-christmas-tree-dec12",
                "juvenile-justice-minors-debate-dec12",
                "female-climate-activists-abuse-dec12",
                "uk-teacher-free-speech-cleared-dec12"
            ],
            "rightDigestSlugs": [
                "uk-orthodox-digital-divide-dec12",
                "edward-lucie-smith-poetry-legacy-dec12",
                "don-mclean-american-pie-legacy-dec12",
                "glam-rock-guitar-awakening-dec12"
            ]
        },
        "2026-12-11": {
            "dateStr": "Friday December 11 2026",
            "editionLabel": "2026年12月11日 (金) 号 【全12記事・アーカイブ】",
            "tagline": "特集：英気象庁が2027年観測史上最高気温を予測・AIがもたらす未曾有の所得格差・英エリトリア渡航禁止措置で外交衝突・AIレーザー除草ロボット・英Aレベル試験の選択式拡大案",
            "topLeadSlug": "met-office-2027-hottest-year-forecast-dec11",
            "subLeadSlugs": [
                "ai-income-inequality-workers-machines-dec11",
                "eritrea-uk-visa-ban-clash-dec11",
                "ai-laser-robots-weed-killing-dec11"
            ],
            "leftDispatches": [
                "uk-exams-multiple-choice-ofqual-dec11",
                "solid-fuel-heating-lung-decline-dec11",
                "bereaved-families-state-deaths-oversight-dec11",
                "foreign-prison-officers-visa-extension-dec11"
            ],
            "rightDigestSlugs": [
                "cat-sized-crocodile-ancestor-idaho-dec11",
                "ethel-caterham-oldest-person-dies-dec11",
                "desmond-tutu-documentary-review-dec11",
                "audrey-hepburn-rival-films-dec11"
            ]
        },
        "2026-12-10": {
            "dateStr": "Thursday December 10 2026",
            "editionLabel": "2026年12月10日 (木) 号 【全12記事・アーカイブ】",
            "tagline": "特集：大西洋海流AMOC崩壊の存亡危機・伊とNASA初の月面居住施設契約・中国オープンAIのサイバー攻撃性能・スーダン破綻国家化への警鐘・データセンター投資と雇用効果",
            "topLeadSlug": "atlantic-current-amoc-collapse-threat-dec10",
            "subLeadSlugs": [
                "italy-nasa-moon-habitat-deal-dec10",
                "chinese-open-weight-ai-cyber-attacks-dec10",
                "sudan-war-failed-state-hamdok-warning-dec10"
            ],
            "leftDispatches": [
                "scotland-datacentre-investment-jobs-analysis-dec10",
                "infant-measles-early-vaccine-guidance-dec10",
                "jcb-chief-questioned-mps-russia-claims-dec10",
                "melrose-industries-buyout-bid-ftse-dec10"
            ],
            "rightDigestSlugs": [
                "pallid-harrier-rare-bird-sightings-britain-dec10",
                "spotify-wrapped-audio-twin-disconnection-dec10",
                "sundance-2027-boulder-lineup-announced-dec10",
                "porto-stuns-liverpool-champions-league-dec10"
            ]
        },
        "2026-12-09": {
            "dateStr": "Wednesday December 9 2026",
            "editionLabel": "2026年12月9日 (水) 号 【全12記事・アーカイブ】",
            "tagline": "特集：AI解析で海王星外側に新準惑星発見・化石燃料CO2排出が過去最高・英大学4.4万人に閉校リスク・共同正犯法の不公正問題・映画『デューン PART3』公開評",
            "topLeadSlug": "dwarf-planet-ai-neptune-dec09",
            "subLeadSlugs": [
                "fossil-fuel-carbon-emissions-record-dec09",
                "uk-universities-closure-risk-dec09",
                "joint-enterprise-law-injustice-dec09"
            ],
            "leftDispatches": [
                "oldest-elephant-butchery-ethiopia-dec09",
                "hargreaves-lansdown-cyber-attack-dec09",
                "nhs-maternity-inequalities-pledge-dec09",
                "penal-populism-uk-prisons-crisis-dec09"
            ],
            "rightDigestSlugs": [
                "london-school-fined-sanctions-breach-dec09",
                "dune-part-three-villeneuve-review-dec09",
                "rsc-three-musketeers-glam-rock-dec09",
                "mbappe-real-madrid-arsenal-clash-dec09"
            ]
        },
        "2026-12-08": {
            "dateStr": "Tuesday December 8 2026",
            "editionLabel": "2026年12月8日 (火) 号 【全12記事・アーカイブ】",
            "tagline": "特集：テスラとスペースXの合併協議打ち切り・独自動車産業の受注急減・UAEスーダン同盟離脱と国連事務総長選・気候危機が直撃するクリスマスチョコ高騰・英データセンターCO2訴訟",
            "topLeadSlug": "tesla-spacex-merger-talks-end-dec08",
            "subLeadSlugs": [
                "german-car-industry-orders-slump-dec08",
                "uae-exits-sudan-quad-alliance-dec08",
                "bedfordshire-datacentre-co2-legal-challenge-dec08"
            ],
            "leftDispatches": [
                "climate-crisis-christmas-chocolate-prices-dec08",
                "scotland-salmon-farming-legal-tactics-dec08",
                "brazil-racial-segregation-map-project-dec08",
                "uk-new-barristers-diversity-global-good-dec08"
            ],
            "rightDigestSlugs": [
                "geminids-meteor-shower-starwatch-dec08",
                "wigan-wild-beavers-reintroduction-dec08",
                "golden-globe-nominations-2027-odyssey-dec08",
                "f1-2026-kimi-antonelli-awards-dec08"
            ]
        },
        "2026-12-07": {
            "dateStr": "Monday December 7 2026",
            "editionLabel": "2026年12月7日 (月) 号 【全12記事・アーカイブ】",
            "tagline": "特集：英ヒルズボロ法案最終修正を巡る対立・公務員説明責任と議会特権・現代奴隷制5000万人の現実・ケニア野生動物保護区長逮捕・北極圏シロクマと気候危機",
            "topLeadSlug": "hillsborough-law-amendment-dec07",
            "subLeadSlugs": [
                "public-servants-accountability-bill-dec07",
                "modern-slavery-century-convention-dec07",
                "kenya-ol-pejeta-conservation-arrest-dec07"
            ],
            "leftDispatches": [
                "bt-engineers-abuse-surge-dec07",
                "tonsillitis-nhs-surgery-rules-dec07",
                "nuisance-bear-arctic-climate-dec07",
                "george-piro-saddam-interrogation-dec07"
            ],
            "rightDigestSlugs": [
                "dining-across-divide-scotland-dec07",
                "ibrahim-mahama-art-power-list-dec07",
                "cliff-richard-oldest-uk-no1-dec07",
                "ray-gunn-brad-bird-animation-dec07"
            ]
        },
        "2026-12-06": {
            "dateStr": "Sunday December 6 2026",
            "editionLabel": "2026年12月6日 (日) 号 【全12記事・アーカイブ】",
            "tagline": "特集：英ビジネス相が新規AI規制法を否定・NHS廊下診療ワースト病院公表へ・AIデータセンター建設への地域反発・カシミール湖生態系危機・ロンドンの暗渠河川再生計画",
            "topLeadSlug": "uk-rejects-new-ai-regulation-law-dec06",
            "subLeadSlugs": [
                "nhs-corridor-care-crisis-league-tables-dec06",
                "scotland-ai-datacentres-local-rebellion-dec06",
                "kashmir-wular-lake-ecological-collapse-dec06"
            ],
            "leftDispatches": [
                "uk-online-creators-ad-rules-trust-dec06",
                "premier-league-manchester-city-verdict-dec06",
                "london-buried-rivers-daylighting-drive-dec06",
                "england-neighbourhood-recovery-teams-dec06"
            ],
            "rightDigestSlugs": [
                "uk-apricot-kernel-supplement-ban-call-dec06",
                "new-wave-film-composers-behemoth-dec06",
                "global-majority-bush-theatre-thriller-dec06",
                "tottenham-arsenal-north-london-derby-dec06"
            ]
        },
        "2026-12-05": {
            "dateStr": "Saturday December 5 2026",
            "editionLabel": "2026年12月5日 (土) 号 【全12記事・アーカイブ】",
            "tagline": "特集：ロンドンで超党派のAI規制要求デモ・独がナチス略奪の先史遺物をギリシャへ返還・英農家の自然保護補助金削減懸念・英EU若者移動制度枠判明・NASA宇宙マラソン挑戦",
            "topLeadSlug": "london-protesters-demand-ai-regulation-dec05",
            "subLeadSlugs": [
                "germany-returns-prehistoric-artefacts-greece-dec05",
                "england-farmers-nature-funding-dec05",
                "uk-eu-youth-mobility-places-dec05"
            ],
            "leftDispatches": [
                "ai-medical-influencers-supplements-dec05",
                "england-fire-chiefs-flood-funding-dec05",
                "nigerian-journalists-cyberstalking-detention-dec05",
                "naga-ancestors-remains-repatriation-dec05"
            ],
            "rightDigestSlugs": [
                "nasa-astronaut-space-marathon-dec05",
                "nasa-contractor-stolen-lunar-wheel-dec05",
                "uk-university-international-student-licence-dec05",
                "tupac-tapes-netflix-documentary-dec05"
            ]
        },
        "2026-12-04": {
            "dateStr": "Friday December 4 2026",
            "editionLabel": "2026年12月4日 (金) 号 【全12記事・アーカイブ】",
            "tagline": "特集：OpenAI・MS・Anthropicら次世代暗号への緊急移行を共同声明・豪NSW原生林伐採2030年終了へ・EU異常気象被害1120億ユーロ倍増・中国のロボット感情遮断スイッチ案・世界チェス選手権第8局",
            "topLeadSlug": "openai-anthropic-microsoft-urgent-encryption-switch",
            "subLeadSlugs": [
                "nsw-ends-native-forest-logging-by-2030",
                "eu-extreme-weather-costs-112bn-double",
                "australia-ai-copyright-shakeup-in-doubt"
            ],
            "leftDispatches": [
                "china-proposes-emotions-kill-switch-robot-companions",
                "norway-ousts-nobel-peace-prize-chief",
                "lightning-strikes-could-increase-140-percent-heating",
                "gambia-voters-drop-marbles-electoral-process"
            ],
            "rightDigestSlugs": [
                "england-universities-14bn-loss-foreign-students",
                "eu-accuses-meta-scam-ads-facebook-instagram",
                "art-basel-miami-artists-confront-ai-tech",
                "gukesh-sindarov-draw-game-8-world-chess"
            ]
        },
        "2026-12-03": {
            "dateStr": "Thursday December 3 2026",
            "editionLabel": "2026年12月3日 (木) 号 【全12記事・アーカイブ】",
            "tagline": "特集：ガイア宇宙望遠鏡が解き明かす天の川銀河の謎・大西洋海流AMOC崩壊の危機シミュレーション・NHS心筋梗塞10年予測AI検査・英GCSE定番文学見直し・スカラ座『オテロ』黒塗り廃止",
            "topLeadSlug": "gaia-space-telescope-goldmine-milky-way",
            "subLeadSlugs": [
                "experts-wargame-atlantic-current-amoc-collapse",
                "nhs-ai-test-predict-heart-attack-decade",
                "animal-farm-lord-of-flies-dropped-gcse"
            ],
            "leftDispatches": [
                "china-smuggles-banned-ai-chips-export-controls",
                "syria-ex-general-arrested-france-chemical-attacks",
                "britons-urged-two-bank-accounts-ai-cyberattacks",
                "business-insider-cuts-quarter-staff-ai-traffic"
            ],
            "rightDigestSlugs": [
                "pennsylvania-measles-outbreak-worst-decades",
                "milan-la-scala-drops-blackface-otello-opera",
                "maceo-parker-funk-saxophonist-dies-83",
                "classical-concert-mind-wanders-listening"
            ]
        },
        "2026-12-02": {
            "dateStr": "Wednesday December 2 2026",
            "editionLabel": "2026年12月2日 (水) 号 【全12記事・アーカイブ】",
            "tagline": "特集：温暖化でエルニーニョ確率6倍・ウォーレン・バフェット氏死去・マイケル・ケイン卿死去・OpenAIが英最難関サイバー試験突破・世界短水路400m自由形世界新",
            "topLeadSlug": "global-heating-el-nino-six-times-more-likely",
            "subLeadSlugs": [
                "warren-buffett-famed-investor-dies-96",
                "michael-caine-british-cinema-icon-dies-93",
                "openai-frontier-model-cracks-uk-cyber-test"
            ],
            "leftDispatches": [
                "los-angeles-community-closes-1800-oilwells",
                "ford-ends-car-production-germany-century",
                "barbie-smartwatch-calorie-counter-fears",
                "uk-business-leaders-protect-diversity-equality-act"
            ],
            "rightDigestSlugs": [
                "norway-university-gender-quotas-men-shortage",
                "primary-schools-teach-spot-conspiracy-theories",
                "wham-last-christmas-cpr-rhythm-lifesaver",
                "lani-pallister-400m-freestyle-world-record"
            ]
        },
        "2026-12-01": {
            "dateStr": "Tuesday December 1 2026",
            "editionLabel": "2026年12月1日 (火) 号 【全12記事・アーカイブ】",
            "tagline": "特集：米アンソロピック耐量子暗号解読とAI安全延期・英原発不明がん血液検査導入・日本の寺社銅窃盗急増・名優らのAI人格権要求・世界チェス選手権第6局",
            "topLeadSlug": "anthropic-cracks-post-quantum-encryption",
            "subLeadSlugs": [
                "darwin-gas-giant-carcinogenic-pollutant",
                "england-gene-blood-test-mystery-cancers",
                "japan-temples-shrines-copper-theft-surge"
            ],
            "leftDispatches": [
                "australia-greens-back-eu-trade-deal",
                "blanchett-winslet-mckellen-ai-deepfakes-action",
                "hawaiian-women-traditional-ocean-navigators",
                "teaching-english-japan-ninja-village-adulthood"
            ],
            "rightDigestSlugs": [
                "doctor-elderly-patient-ageism-healthcare",
                "uk-national-reading-movement-permanent",
                "old-acropolis-museum-reopens-athens-art",
                "sindarov-second-win-world-chess-game-6"
            ]
        },
        "2026-11-30": {
            "dateStr": "Monday November 30 2026",
            "editionLabel": "2026年11月30日 (月) 号 【全12記事・アーカイブ】",
            "tagline": "特集：英5歳からのデジタル教育改革・スペイン右派勝利の欧州衝撃・マカオ民主派実刑・SNSアルゴリズムと若者の主体性・世界チェス選手権第5局",
            "topLeadSlug": "england-five-year-olds-digital-skills-curriculum",
            "subLeadSlugs": [
                "spain-right-triumph-shockwaves-europe",
                "macau-jails-pro-democracy-figure-au-kam-san",
                "chile-arrests-runners-giant-of-tarapaca"
            ],
            "leftDispatches": [
                "social-media-algorithms-youth-agency",
                "jess-wilson-sworn-in-victoria-premier",
                "snowy-hydro-expansion-cost-blowout-inquiry",
                "ukraine-trains-running-under-drone-threat"
            ],
            "rightDigestSlugs": [
                "uk-electricity-pricing-big-bang-reform",
                "social-animals-nature-editorial-lesson",
                "reviving-dying-craft-bucket-making-australia",
                "sindarov-draws-first-blood-world-chess-game-5"
            ]
        },
        "2026-11-29": {
            "dateStr": "Sunday November 29 2026",
            "editionLabel": "2026年11月29日 (日) 号 【全12記事・アーカイブ】",
            "tagline": "特集：欧州ESA初の有人宇宙計画・スペイン総選挙で政権交代・ドゥテルテ前比大統領ICC公判・米地銀破綻・英小6テストに「話す力（Oracy）」導入",
            "topLeadSlug": "europe-esa-first-human-space-programme",
            "subLeadSlugs": [
                "spain-rightwing-majority-ends-sanchez-era",
                "rodrigo-duterte-icc-trial-begins",
                "us-regulators-seize-united-fidelity-bank"
            ],
            "leftDispatches": [
                "mathematicians-grapple-meaning-ai-proofs",
                "margaret-atwood-pelee-island-bird-tower",
                "england-adds-oracy-to-year-6-tests",
                "uk-blue-planet-fund-attenborough-cut"
            ],
            "rightDigestSlugs": [
                "nigeria-documentaries-empower-teenage-brides",
                "help-neets-counter-shrinking-population",
                "crisis-of-relational-intelligence-books",
                "sawe-sub-two-hour-london-marathon-award"
            ]
        },
        "2026-11-28": {
            "dateStr": "Saturday November 28 2026",
            "editionLabel": "2026年11月28日 (土) 号 【全12記事・アーカイブ】",
            "tagline": "特集：台湾民進党が10年来最高の結果・AI暗号解読の衝撃警告・エルニーニョで南米大洪水・英DWPサイバー攻撃・アガサ・クリスティ不朽の魅力",
            "topLeadSlug": "taiwan-dpp-best-election-result-decade",
            "subLeadSlugs": [
                "ai-labs-encryption-breakthrough-warnings",
                "el-nino-floods-peru-ecuador-rivers",
                "argentina-fails-block-falklands-oil-drilling"
            ],
            "leftDispatches": [
                "uk-dwp-confirms-cyber-attack-systems",
                "sainsburys-facial-recognition-error-ban",
                "ai-bots-disrupt-uk-restaurant-bookings",
                "uk-immigration-rules-minor-offences-bar"
            ],
            "rightDigestSlugs": [
                "science-of-surviving-lightning-strike",
                "heatwaves-drought-stunt-uk-brussels-sprouts",
                "agatha-christie-modern-enduring-appeal",
                "marc-marquez-ends-motogp-career-valencia"
            ]
        },
        "2026-11-27": {
            "dateStr": "Friday November 27 2026",
            "editionLabel": "2026年11月27日 (金) 号 【全12記事・アーカイブ】",
            "tagline": "特集：SpaceX宇宙データセンター承認に天文学者が懸念・除草剤とがん研究・カナダ最高裁の宗教シンボル判決・ベルギーGoogle建設停止・英学校で読書時間義務化",
            "topLeadSlug": "astronomers-alarmed-spacex-space-datacenters",
            "subLeadSlugs": [
                "three-studies-link-glyphosate-to-cancer",
                "canada-top-court-quebec-religious-symbols",
                "belgium-halts-google-datacentre-permits"
            ],
            "leftDispatches": [
                "uk-labour-backs-anti-slapp-press-bill",
                "new-zealand-election-coalition-results",
                "england-schools-reading-for-pleasure-time",
                "york-lab-houses-indoor-air-quality"
            ],
            "rightDigestSlugs": [
                "australia-500-year-king-jarrah-tree-cut",
                "retailers-ai-shopping-bots-liability",
                "metaphor-zoo-animals-in-language-review",
                "ecojustice-play-wins-shakespeares-globe-prize"
            ]
        },
        "2026-11-26": {
            "dateStr": "Thursday November 26 2026",
            "editionLabel": "2026年11月26日 (木) 号 【全12記事・アーカイブ】",
            "tagline": "特集：世界の河川・湖の水位が急低下・英法廷での未申告AI利用問題・過密住宅と学力格差・英ストーカー新法・ボブ・ディラン85歳の熱唱",
            "topLeadSlug": "global-rivers-lakes-water-levels-fall",
            "subLeadSlugs": [
                "uk-courts-undisclosed-ai-use-2026",
                "overcrowded-homes-lower-gcse-results",
                "us-senate-bill-clean-water-protections"
            ],
            "leftDispatches": [
                "england-wales-new-stalking-offence",
                "uk-eu-reset-treaties-published",
                "uk-homeowners-mortgage-payment-jump",
                "nhs-hospitals-england-flu-surge"
            ],
            "rightDigestSlugs": [
                "britain-contraceptive-pill-usage-decline",
                "oxford-museum-displays-gaidinliu-belongings",
                "theatres-bringing-audiences-on-stage",
                "bob-dylan-at-85-uk-tour-review"
            ]
        },
        "2026-11-25": {
            "dateStr": "Wednesday November 25 2026",
            "editionLabel": "2026年11月25日 (水) 号 【全12記事・アーカイブ】",
            "tagline": "特集：NASA小惑星衝突後の近接画像・中国初の外国人宇宙飛行士・データセンターが招くアマゾン違法採掘・NY家賃凍結訴訟で市長勝訴・GTA VIとクラシック音楽",
            "topLeadSlug": "nasa-dart-dimorphos-asteroid-closeup",
            "subLeadSlugs": [
                "china-sends-first-pakistani-astronaut",
                "amazon-illegal-tin-mining-datacentres",
                "nyc-judge-upholds-mamdani-rent-freeze"
            ],
            "leftDispatches": [
                "us-inflation-climbs-energy-prices",
                "ai-mathematics-pride-before-fall",
                "drone-superpowers-ghost-strikes-civilians",
                "malawi-hospitals-severe-medicine-shortage"
            ],
            "rightDigestSlugs": [
                "added-caffeine-products-health-risks",
                "oat-sales-soar-natures-ozempic",
                "gta-vi-classical-music-yuja-wang",
                "in-waves-animated-film-review"
            ]
        },
        "2026-11-24": {
            "dateStr": "Tuesday November 24 2026",
            "editionLabel": "2026年11月24日 (火) 号 【全12記事・アーカイブ】",
            "tagline": "特集：NvidiaフアンCEO電撃復帰・AIがチェスを制した先の希望・豪州大学財政と留学生論争・植物性ランチで1500万トン削減・スーパーマリオとルネサンス美術",
            "topLeadSlug": "jensen-huang-reinstated-nvidia-ceo",
            "subLeadSlugs": [
                "ai-conquered-chess-human-hope",
                "australia-university-funding-crisis-students",
                "australia-plant-based-lunches-emissions"
            ],
            "leftDispatches": [
                "mass-tech-outages-cyber-resilience",
                "australia-secret-defence-bill-criticism",
                "warming-winters-threaten-cranberry-harvest",
                "ultra-processed-food-five-day-experiment"
            ],
            "rightDigestSlugs": [
                "smart-car-tracking-abuse-warning",
                "victoria-election-young-voters-wildcard",
                "super-mario-explains-renaissance-art",
                "uk-confirmed-2035-womens-world-cup-host"
            ]
        },
        "2026-11-23": {
            "dateStr": "Monday November 23 2026",
            "editionLabel": "2026年11月23日 (月) 号 【全12記事・アーカイブ】",
            "tagline": "特集：COP31決裂で国連気候サミット改革論・ロシア宇宙核兵器報道に独が危機感・ICJジェノサイド新先例・AI玩具販売停止要請・脳の10%神話の真相",
            "topLeadSlug": "cop31-failure-un-climate-reform",
            "subLeadSlugs": [
                "russia-space-nuclear-german-intelligence",
                "icj-myanmar-genocide-legal-precedent",
                "child-safety-ai-toys-amazon-ebay"
            ],
            "leftDispatches": [
                "madagascar-rare-frog-gold-mining",
                "brain-ten-percent-myth-debunked",
                "chamonix-lac-blanc-tourist-limits",
                "nyc-ebike-fare-cap-mamdani"
            ],
            "rightDigestSlugs": [
                "bbc-tv-licence-fee-decline-report",
                "gaza-students-ireland-visa-victory",
                "theaster-gates-american-porcelain-factory",
                "spielberg-pta-western-film-project"
            ]
        },
        "2026-11-22": {
            "dateStr": "Sunday November 22 2026",
            "editionLabel": "2026年11月22日 (日) 号 【全12記事・アーカイブ】",
            "tagline": "特集：韓国教育相がAI不正試験問題で辞任・数学者ケン・オノのAI時代論・赤十字が自律兵器規制に警鐘・米留学生激減・トルストイを流行らせたサッカー選手",
            "topLeadSlug": "south-korea-minister-ai-exam-scandal",
            "subLeadSlugs": [
                "ken-ono-mathematics-age-of-ai",
                "red-cross-autonomous-weapons-warning",
                "us-immigration-crackdown-international-students"
            ],
            "leftDispatches": [
                "lewis-pugh-strait-of-hormuz-swim",
                "explaining-psychosomatic-illnesses-science",
                "uk-eu-food-trade-alignment-deal",
                "uk-offshore-tax-havens-one-trillion"
            ],
            "rightDigestSlugs": [
                "black-friday-ai-scam-storefronts",
                "berlin-kraftwerk-military-ai-outrage",
                "footballer-booktuber-tolstoy-bestseller",
                "alcaraz-first-atp-finals-title"
            ]
        },
        "2026-11-21": {
            "dateStr": "Saturday November 21 2026",
            "editionLabel": "2026年11月21日 (土) 号 【全12記事・アーカイブ】",
            "tagline": "特集：Claude活用でリーマン予想証明を外部検証・国連自律型兵器交渉が決裂・COP31化石燃料対立と中国電化宣言・アラスカ交雑カニ・GTA VI初日38億ドル",
            "topLeadSlug": "claude-riemann-math-verification",
            "subLeadSlugs": [
                "un-autonomous-weapons-talks-collapse",
                "cop31-saudi-fossil-fuel-showdown",
                "china-low-carbon-electrification-pledge"
            ],
            "leftDispatches": [
                "alaska-bering-sea-hybrid-crabs",
                "robotic-hands-future-of-humanity",
                "ai-companion-breakup-trauma",
                "rohingya-survivors-myanmar-stories"
            ],
            "rightDigestSlugs": [
                "coreweave-debt-ai-cloud-boom",
                "ebola-outbreak-congo-lessons",
                "philippe-parreno-sydney-desert-art",
                "gta-vi-record-first-day-sales"
            ]
        },
        "2026-11-20": {
            "dateStr": "Friday November 20 2026",
            "editionLabel": "2026年11月20日 (金) 号 【全12記事・アーカイブ】",
            "tagline": "特集：ICJロヒンギャ・ジェノサイド認定・米中露平和宣言の盲点・IEAデータセンター排出70%増警告・重力通信実験・アンソロピック1.3兆ドルIPO",
            "topLeadSlug": "genocide-rohingya-international-court-of-justice-ruling-myanmar",
            "subLeadSlugs": [
                "china-russia-us-agree-peace-statement-no-mention-ukraine-iran-wars",
                "datacentres-to-create-70-more-carbon-emissions-by-2030-iea-report-warns",
                "scientists-communicate-using-gravity-elevator-brick-wall-bathroom-experiment"
            ],
            "leftDispatches": [
                "anthropic-public-trading-ipo",
                "potatoes-moon-base-nasa",
                "ipcc-report-delay-climate-crisis-scientist",
                "london-swiss-cottage-school-worlds-best-school-awards"
            ],
            "rightDigestSlugs": [
                "covid-inquiry-uk-report-lack-of-early-border-controls-virus-spread",
                "un-warns-misuse-security-laws-uk-palestine-action-ban",
                "abandoning-a-cat-by-haruki-murakami-review-an-intimate-meditation-on-family-and-memory",
                "welsh-cymraeg-dub-star-wars-cardiff"
            ]
        },
        "2026-11-19": {
            "dateStr": "Thursday November 19 2026",
            "editionLabel": "2026年11月19日 (木) 号 【全12記事・アーカイブ】",
            "tagline": "特集：米中露3首脳会談社説・ボイジャー1号1光日到達・若年大腸がんと腸内毒素・ICJ判事制裁懸念・日米ポテト戦争",
            "topLeadSlug": "the-guardian-view-on-the-trump-xi-and-putin-meeting-it-may-be-a-first-but-its-not-progress",
            "subLeadSlugs": [
                "nasa-voyager-1-pale-blue-dot",
                "bacterial-toxin-e-coli-bowel-cancer-under-50s",
                "us-sanctions-icj-judges-myanmar-genocide-ruling-israel-gaza-court"
            ],
            "leftDispatches": [
                "phantom-forests-in-australian-arid-outback-used-to-create-carbon-credits-meant-to-offset-emissions-report-claims",
                "offshore-wind-farms-artificial-reef-experiment-fishing-industry",
                "social-media-ban-once-in-a-generation-study",
                "potato-war-japan-76-year-ban-american-imported-potatoes"
            ],
            "rightDigestSlugs": [
                "nhs-england-staff-snooping-patients-records",
                "cambridge-word-of-the-year-human",
                "waymo-pulls-driverless-taxis-us-freeways",
                "sam-fender-harry-styles-and-billie-eilish-to-be-youngest-glastonbury-headliners-of-21st-century"
            ]
        },
        "2026-11-18": {
            "dateStr": "Wednesday November 18 2026",
            "editionLabel": "2026年11月18日 (水) 号 【全12記事・アーカイブ】",
            "tagline": "特集：米「麻疹排除国」認定喪失・露サウジ豪CO2輸出トップ3・英俳優AIデジタル複製権利合意・フアン氏米議会証言・極渦反転と寒波",
            "topLeadSlug": "us-measles-outbreak-elimination-status",
            "subLeadSlugs": [
                "russia-saudi-arabia-and-australia-named-as-biggest-co2-exporters-in-history",
                "actors-uk-rights-digital-replicas-ai-protections",
                "jensen-huang-testify-congress-nvidia-affair-spy"
            ],
            "leftDispatches": [
                "polar-vortex-flipped-uk-snow-explainer",
                "the-guardian-view-on-climate-debt-a-vicious-cycle-the-world-must-break-at-cop31",
                "australia-gender-pay-gap-falls-below-20-percent-for-first-time",
                "uk-unemployment-wage-growth-milburn-report"
            ],
            "rightDigestSlugs": [
                "paul-kelly-albanese-ai-copyright-protections-creatives-campaign",
                "birmingham-university-shakespeare-institute-stratford-upon-avon",
                "would-more-hands-on-dads-create-a-more-peaceful-world-this-pioneering-scientist-thinks-so",
                "tiger-woods-return-hero-world-challenge-golf"
            ]
        },
        "2026-11-17": {
            "dateStr": "Tuesday November 17 2026",
            "editionLabel": "2026年11月17日 (火) 号 【全12記事・アーカイブ】",
            "tagline": "特集：豪米AI供給網協定とQuad・国連AI気候誤情報警告・米DC排出量デンマーク並・新ボンドにロバート・パティンソン・EUルワンダ送還ハブ",
            "topLeadSlug": "albanese-treads-tightrope-in-upcoming-trump-meeting-wanting-indo-pacific-engagement-and-end-to-iran-and-ukraine-wars",
            "subLeadSlugs": [
                "ai-models-fallible-denial-climate-science-unesco-cop31",
                "datacenter-emissions-study",
                "new-james-bond-announced-and-the-names-pattinson-robert-pattinson"
            ],
            "leftDispatches": [
                "eu-states-immigration-return-hubs-rwanda",
                "microsoft-global-outage-cause",
                "home-insurance-premiums-inflation-unaffordable-australia-natural-disasters",
                "europes-wadden-sea-is-a-natural-wonder-so-why-might-it-join-the-world-heritage-in-danger-list"
            ],
            "rightDigestSlugs": [
                "ministers-to-end-palantir-contract-nhs-england-2029",
                "uk-blood-services-urgent-appeal-donations-winter",
                "near-philistine-fury-shakespeare-institute-plan-leave-stratford-upon-avon-edgbaston",
                "grammy-nominations-2027-female-artists"
            ]
        },
        "2026-11-16": {
            "dateStr": "Monday November 16 2026",
            "editionLabel": "2026年11月16日 (月) 号 【全12記事・アーカイブ】",
            "tagline": "特集：ガザ冬期支援4カ国要請・GTA VI 13年ぶり発売・伊メタ社8.87億ユーロ制裁金・APEC/ASEAN首脳外交・偽CAPTCHA詐欺",
            "topLeadSlug": "australia-uk-canada-italy-urge-israel-critical-aid-gaza-winter-ntwnfb",
            "subLeadSlugs": [
                "grand-theft-auto-gta-vi-first-new-game-released-in-13-years",
                "italy-fines-meta-887m-for-accessing-android-users-photos-and-videos",
                "asia-diplomatic-summits-trump-xi-putin-apec-asean"
            ],
            "leftDispatches": [
                "captcha-scam-computer-malicious-software",
                "the-guardian-view-on-cop31-the-green-transition-must-not-be-derailed",
                "the-guardian-view-on-civil-service-reform-ai-cannot-conjure-a-capable-state-on-its-own",
                "gender-diverse-australian-sailors-barred-from-us-submarines-despite-aukus-deal-documents-reveal-ntwnfb"
            ],
            "rightDigestSlugs": [
                "us-judge-blocks-trumps-plan-to-renovate-historic-dc-golf-course",
                "vaccine-policy-rfk-jr-trump-administration",
                "stage-version-tv-series-its-a-sin-trailer",
                "philippines-carmelle-wins-first-eurovision-contest-in-asia"
            ]
        },
        "2026-11-15": {
            "dateStr": "Sunday November 15 2026",
            "editionLabel": "2026年11月15日 (日) 号 【全12記事・アーカイブ】",
            "tagline": "特集：スーパー・エルニーニョCOP31警告・韓国大学入試AI不正・プラハ報道自由デモ・ロヒンギャICJ審理・スコットランド天然カキ復活",
            "topLeadSlug": "el-nino-cop31-turkey-climate",
            "subLeadSlugs": [
                "ai-cheating-south-korea-college-entrance-exam",
                "czechia-protest-prague-media-freedom",
                "myanmar-rohingya-genocide-icj"
            ],
            "leftDispatches": [
                "ethnic-minorities-wales-police-facial-scans-data",
                "return-of-the-wild-oyster-conservationists-bring-shellfish-back-from-local-extinction-off-scottish-coast",
                "no-free-lunch-milburn-mcfadden-kuenssberg-uk-benefits-youth-unemployment-neet",
                "estonia-to-close-all-border-crossings-with-russia-after-attack-on-drone-maker"
            ],
            "rightDigestSlugs": [
                "women-pardoned-abortion-england-wales",
                "digital-finance-products-abuse-against-young-women-and-girls-report",
                "reclaiming-mary-cassatt-putting-overlooked-american-artist-back-at-heart-of-impressionism",
                "spain-england-nations-league-match-report"
            ]
        },
        "2026-11-14": {
            "dateStr": "Saturday November 14 2026",
            "editionLabel": "2026年11月14日 (土) 号 【全12記事・アーカイブ】",
            "tagline": "特集：新ヤルタ体制と米中露・SpaceXスターシップ同時回収・英国有機サーモン環境問題・スーダンドローン戦・AI文学界の衝撃",
            "topLeadSlug": "yalta-trump-xi-putin-china-apec",
            "subLeadSlugs": [
                "spacex-starship-double-catch",
                "salmon-organic-british-farmed-environmental-welfare",
                "ecuadorian-fishermen-lawsuit-trump-boat-strike"
            ],
            "leftDispatches": [
                "children-iengland-prescribed-weight-loss-jabs",
                "bristol-first-uk-wetland-city-flood",
                "nhs-england-62-day-cancer-treatment-target-by-10000-patients",
                "drones-redefining-warfare-sudan-massacring-civilians"
            ],
            "rightDigestSlugs": [
                "asylum-seekers-crowborough-torture-survivors-military-camp",
                "interest-rate-rises-inflation-bank-of-england-chief-economist",
                "its-like-the-wild-west-how-ai-has-rocked-the-literary-world",
                "u2-tickets-stubhub-bot-culture-secretary-resale"
            ]
        },
        "2026-11-13": {
            "dateStr": "Friday November 13 2026",
            "editionLabel": "2026年11月13日 (金) 号 【全12記事・アーカイブ】",
            "tagline": "特集：COP31電力時代と化石燃料・ゲーデル未発表ノートAI解読・ユークリッド宇宙望遠鏡9億銀河・薪ストーブ大気汚染・Microsoft障害",
            "topLeadSlug": "cop-31-electricity-energy-fossil-fuels-fatih-birol-iea",
            "subLeadSlugs": [
                "kurt-godel-notebooks-ai-helps-unlock-hidden-discoveries-man-who-transformed-maths",
                "iran-us-radar-bahrain-sirik-hormuz",
                "children-criminal-records-england-wales-labour"
            ],
            "leftDispatches": [
                "european-euclid-mission-reveals-900m-galaxies-secrets-dark-universe",
                "wood-burning-stoves-pollution-traffic-exhaust-children",
                "ai-uk-finance-jobs-bournemouth-tech",
                "storm-charles-floods-flight-cancellations-southern-europe-weather"
            ],
            "rightDigestSlugs": [
                "uk-ministers-look-at-quick-ways-to-limit-ndas-after-walliams-allegations",
                "how-microsoft-outage-has-affected-key-public-services-in-the-uk",
                "ireland-banned-books-room-censorship",
                "zimbabwean-author-simbarashe-kundizeza-cleared-ai-caine-prize-winning-story"
            ]
        },
        "2026-11-12": {
            "dateStr": "Thursday November 12 2026",
            "editionLabel": "2026年11月12日 (木) 号 【全12記事・アーカイブ】",
            "tagline": "特集：大学課題AI採点の限界・沈みゆく環礁国COP直訴・スペイン家賃ゼネスト・サウジ鞭打ち判決・車椅子2年待ち危機",
            "topLeadSlug": "ai-close-to-impossible-assess-university-coursework-regulator",
            "subLeadSlugs": [
                "the-world-we-know-is-over-marshall-islands-president-cop31",
                "spain-general-strike-housing-costs",
                "woman-in-saudi-arabia-sentenced-to-100-lashes-for-giving-birth-outside-marriage"
            ],
            "leftDispatches": [
                "one-flowered-wintergreen-rescue-eroding-coast-scotland",
                "tories-raise-state-pension-age-70-triple-lock-torsten-bell",
                "disabled-people-in-england-have-to-wait-up-to-two-years-for-wheelchairs",
                "bank-of-england-inflation-response-risks-higher-interest-rates-for-longer"
            ],
            "rightDigestSlugs": [
                "democrats-hegseth-impeachment-vote",
                "russell-brand-david-walliams-noughties-culture-girls-women",
                "aldi-cuts-hundreds-of-uk-head-office-and-logistics-roles-global-cost-trimming",
                "mini-record-player-on-track-for-no-1-in-christmas-toy-parade"
            ]
        },
        "2026-11-10": {
            "dateStr": "Tuesday November 10 2026",
            "editionLabel": "2026年11月10日 (火) 号 【全12記事・アーカイブ】",
            "tagline": "特集：スティッフパーソン症候群新薬・英再エネ増税駆け込み・国防長官弾劾決議・露軍戦死データ・光害市民科学",
            "topLeadSlug": "medical-breakthrough-offers-hope-to-people-with-same-stiff-person-syndrome-as-celine-dion",
            "subLeadSlugs": [
                "uk-households-green-energy-installer-rush-april-vat-hike",
                "pete-hegseth-impeachment-thomas-massie",
                "russians-killed-ukraine-war-leaked-data"
            ],
            "leftDispatches": [
                "starwatch-count-stars-find-out-how-dark-sky-is",
                "burnham-homelessness-pledge-rough-sleeping-england",
                "uk-young-people-job-work-employment-crisis-paul-nowak-milburn-review",
                "donald-trump-humiliated-angry-europe"
            ],
            "rightDigestSlugs": [
                "russell-brand-sentenced-rape-sexual-assault",
                "judo-star-teddy-riner-plan-france-presidential-election",
                "u2-carnaval-de-luz-review",
                "nvidia-jensen-huang-affair-trump-musk"
            ]
        },
        "2026-11-09": {
            "dateStr": "Monday November 9 2026",
            "editionLabel": "2026年11月9日 (月) 号 【全12記事・アーカイブ】",
            "tagline": "特集：エヌビディアCEO監視疑惑・負傷兵ドローン救出・中国BYD家宅捜索・効率性の罠・プレミア4-4死闘",
            "topLeadSlug": "nvidia-jensen-huang-investigation-foreign-intelligence-targeting",
            "subLeadSlugs": [
                "ukraine-drone-casualty-evacuation-frontline-medical-rescue",
                "chinese-carmaker-byd-offices-raided-netherlands-copycat-claim",
                "the-efficiency-trap-why-optimising-everything-can-backfire"
            ],
            "leftDispatches": [
                "ai-home-energy-optimisation-heating-bills-smart-thermostats",
                "trump-signals-hardline-pivot-following-midterm-election-setbacks",
                "israel-coalition-negotiations-eisenkot-netanyahu-allies",
                "abdul-el-sayed-public-health-epidemiology-politics"
            ],
            "rightDigestSlugs": [
                "cruise-ship-pianist-maritime-survival-nine-hours-open-ocean",
                "willie-nelson-reflections-on-longevity-country-music-memoir",
                "influencer-combat-sports-civil-disorder-dublin-ireland",
                "premier-league-thriller-manchester-united-aston-villa-dorgu"
            ]
        },
        "2026-11-06": {
            "dateStr": "Friday November 6 2026",
            "editionLabel": "2026年11月6日 (金) 号 【全12記事・アーカイブ】",
            "tagline": "特集：仏血液事業所サイバー攻撃・ナスダック急落・BMW再編・マンチェスター都市外交・パイナップルピザ解雇",
            "topLeadSlug": "france-national-blood-service-hack-cyber-attack-europe",
            "subLeadSlugs": [
                "nasdaq-heading-for-worst-day-in-18-months-as-wall-street-sustains-widespread-losses",
                "bmw-warns-on-profits-counts-cost-plan-for-8000-job-cuts",
                "andy-burnham-to-unveil-eu-trade-deals-brexit"
            ],
            "leftDispatches": [
                "m-and-s-recover-from-cyber-attack-profits-bounce-back",
                "protect-poundland-mps-tell-government-retail",
                "bt-cuts-jobs-cost-saving-programme-profit-share-price",
                "virgin-media-o2-cut-jobs-cost-savings-telecoms-ai"
            ],
            "rightDigestSlugs": [
                "rogue-energy-bosses-and-brokers-face-crackdown-on-mis-selling",
                "misogyny-and-sexism-of-russell-brand-case-have-not-gone-away-say-tv-insiders",
                "italian-chef-sacked-refusing-pineapple-on-pizza-australia-fair-work",
                "tenerife-footballer-jesus-de-miguel-hospital-collision"
            ]
        },
        "2026-11-05": {
            "dateStr": "Thursday November 5 2026",
            "editionLabel": "2026年11月5日 (木) 号 【全12記事】",
            "tagline": "特集：ペンギン糞と南極雪解け・途上国債務94兆ドル危機・英中銀利下げ・豪SNS禁止法・豪バスルームクジャク騒動",
            "topLeadSlug": "how-penguin-poo-is-making-antarctic-snow-melt-faster",
            "subLeadSlugs": [
                "developing-country-debt-record-94tn-high-world-bank-data",
                "bank-of-england-raises-interest-rates-first-increase-for-more-than-three-years",
                "democrats-midterms-triumph-renewable-energy-industry-donald-trump"
            ],
            "leftDispatches": [
                "worlds-wettest-rainstorms-getting-worse-flood-drought-risk",
                "hex-the-peacock-found-in-brisbane-bathroom",
                "britains-housing-market-unlikely-to-recover-until-2028-says-savills",
                "us-dollar-slides-democrats-midterm-election-win-growth-fears"
            ],
            "rightDigestSlugs": [
                "teen-social-media-ban-burden-freedom-of-political-communication-reddit",
                "henry-nowak-killer-vickrum-digwa-should-have-had-longer-sentence-court-of-appeal-hears",
                "camden-market-london-sale-labtech-billionaire-teddy-sagi",
                "broadcaster-nick-sheridan-died-brain-aneurysm-colleagues-tribute"
            ]
        },
        "2026-11-04": {
            "dateStr": "Wednesday November 4 2026",
            "editionLabel": "2026年11月4日 (水) 号 【全12記事】",
            "tagline": "特集：NASAスウィフト望遠鏡復旧・ヒントン教授AI警告・米中間選挙決戦・英食肉工場サイバー攻撃・コリンズ今年の言葉Mogging",
            "topLeadSlug": "nasa-telescope-neil-gehrels-swift-observatory",
            "subLeadSlugs": [
                "ai-godfather-geoffrey-hinton-better-off-without-ai",
                "midterm-voters-republican-democrats-trump-second-term",
                "uk-meat-processing-firms-fridges-heat-up-cyber-attacks"
            ],
            "leftDispatches": [
                "uk-drax-power-station-ai-datacentre",
                "denmark-pushes-for-eu-ban-on-turbo-chickens-as-secret-footage-causes-outrage",
                "pension-income-retirement-for-17m-private-sector-workers",
                "kelloggs-rice-krispies-coco-pops-reformulated-rice-shortage"
            ],
            "rightDigestSlugs": [
                "four-planes-flying-across-europe-targeted-by-bomb-threats",
                "well-known-individual-fails-injunction-bid-guardian-itn",
                "mogging-crowned-collins-word-of-the-year",
                "china-first-ai-generated-film-flops-cinema-future"
            ]
        },
        "2026-11-03": {
            "dateStr": "Tuesday November 3 2026",
            "editionLabel": "2026年11月3日 (火) 号 【全12記事】",
            "tagline": "特集：金星・月・スピカ三重整列・ロバと雄牛の異種間愛着・北極極渦分裂寒波・豪州16歳未満SNS禁止違憲訴訟",
            "topLeadSlug": "starwatch-catch-the-striking-trifecta-of-venus-the-moon-and-spica-at-break-of-dawn",
            "subLeadSlugs": [
                "tender-bond-male-donkey-bull-baffles-scientists",
                "polar-vortex-disruption-colder-weather-europe",
                "australia-social-media-ban-high-court-challenge-reddit-digital-freedom-project"
            ],
            "leftDispatches": [
                "british-gas-resume-force-fitting-prepayment-meters-months-after-112m-settlement",
                "nhs-early-warning-system-child-illness-england",
                "counsellors-psychotherapists-statutory-regulation-uk-professional-bodies",
                "nine-of-world-biggest-oil-firms-95bn-profit-third-quarter-iran-war"
            ],
            "rightDigestSlugs": [
                "hackers-fake-nuclear-chemical-threat-alert-kyiv-ukraine-emergency-app",
                "uk-making-up-china-policy-as-it-goes-along-mps",
                "bbc-young-musician-teenage-violinist-sofia-demetriades",
                "john-lewis-christmas-advert-kristin-scott-thomas-glamorous-granny-gift-hunt"
            ]
        },
        "2026-11-02": {
            "dateStr": "Monday November 2 2026",
            "editionLabel": "2026年11月2日 (月) 号 【全12記事・アーカイブ】",
            "tagline": "特集：半世紀ぶりツチハンミョウ再発見・巨額AI投資への市場懸念・北欧データセンター森林伐採捜査・ロンドン自動運転規制",
            "topLeadSlug": "rare-short-necked-oil-beetle-rediscovered-wales",
            "subLeadSlugs": [
                "tech-stocks-drop-earnings-report",
                "finland-criminal-investigation-google-clearing-forest-datacentre",
                "sadiq-khan-calls-cap-numbers-robotaxis-london-streets"
            ],
            "leftDispatches": [
                "indonesia-protests-fire-haze-economy",
                "chancellor-fails-to-guarantee-minimum-wage-pledge-younger-workers-kuenssberg",
                "investors-take-out-36bn-from-binance-after-record-hack-that-stole-billions",
                "uk-willing-to-spend-450m-a-year-on-eu-students-if-it-can-join-made-in-europe-scheme"
            ],
            "rightDigestSlugs": [
                "police-detain-325-people-at-pro-palestine-action-protest-at-us-embassy-in-london",
                "home-secretary-shabana-mahmood-immigration-leave-to-remain-windrush",
                "bedouin-women-success-arab-parties-israel-election",
                "hello-kitty-japanese-spy-show-vivant-china-outcry"
            ]
        },
        "2026-11-01": {
            "dateStr": "Sunday November 1 2026",
            "editionLabel": "2026年11月1日 (日) 号 【全12記事・アーカイブ】",
            "tagline": "特集：野鳥共生農法の大成功・野生動植物取引の実態暴落・ギリシャトルコ大洪水警報・英水質汚染深刻化",
            "topLeadSlug": "this-is-a-robust-recipe-the-experimental-farm-bucking-the-decline-in-uk-birds",
            "subLeadSlugs": [
                "twice-as-many-plants-and-animals-sold-in-wildlife-trade-as-previously-thought-says-report",
                "severe-rainfall-flood-warnings-greece-turkey",
                "ministers-water-bosses-report-performance-worse"
            ],
            "leftDispatches": [
                "fireworks-uk-consultation-campaigners-noise-animal-welfare",
                "poundland-brink-administration-12000-jobs-at-risk",
                "binance-crypto-exchange-hack",
                "how-did-the-spain-train-crash-happen-what-will-investigators-be-asking"
            ],
            "rightDigestSlugs": [
                "erin-patterson-mushroom-murders-appeal-ruling-ntwnfb",
                "mercury-lead-methanol-counterfeit-beauty-products-seized-uk",
                "john-smedley-knitwear-brand-innovating-fashion-tradition-tough-market-manufacturing",
                "basketweavers-get-in-a-twist-over-alexander-skarsgard-wicker-husband"
            ]
        },
        "2026-10-31": {
            "dateStr": "Saturday October 31 2026",
            "editionLabel": "2026年10月31日 (土) 号 【全12記事・アーカイブ】",
            "tagline": "特集：英肥満対策破綻警告・ネット女性蔑視の公衆衛生危機・緑の前庭と猛暑緩和・英豪雨貯水池渇水・スロット賭博税制",
            "topLeadSlug": "uk-government-obesity-plan-doomed-mps-warn",
            "subLeadSlugs": [
                "manosphere-online-misogyny-public-health-policy-lancet-report",
                "greener-front-gardens-air-pollution-summer-heat",
                "shell-profits-double-iran-war-pushes-up-profit-margin-on-oil"
            ],
            "leftDispatches": [
                "haywards-heath-ardingly-reservoir-water-level-drought-england",
                "inside-the-slot-farms-targeted-in-budget-gambling",
                "tuc-leader-union-recognition-private-sector",
                "jd-vance-letter-may-offer-last-chance-to-avert-fresh-conflict-between-us-and-iran"
            ],
            "rightDigestSlugs": [
                "metropolitan-police-refers-itself-to-watchdog-over-meghan-warning-letter",
                "albania-protest-attendance-fine-law",
                "rare-love-letters-french-aristocrat-la-perouse-maritime-mystery",
                "bryan-adams-donald-trump-song"
            ]
        },
        "2026-10-30": {
            "dateStr": "Friday October 30 2026",
            "editionLabel": "2026年10月30日 (金) 号 【全12記事・アーカイブ】",
            "tagline": "特集：海鳥の時差ボケ航法・英賃金開示権・トブラローネ商標訴訟・湾岸和平協定・CD復権",
            "topLeadSlug": "seabird-jet-lag-navigation-nature-study",
            "subLeadSlugs": [
                "uk-workers-right-to-know-pay-gender-disparities-ehrc",
                "gulf-states-multipart-peace-deal-us-iran-tensions",
                "toblerone-trademark-shape-lawsuit-vegan-chocolate"
            ],
            "leftDispatches": [
                "queen-of-spain-butterfly-climate-migration-britain",
                "africa-ebola-outbreak-global-surveillance-uk-health",
                "music-streaming-fatigue-cd-sales-revival-gen-z",
                "datacenter-acoustic-pollution-lawsuit-mississippi"
            ],
            "rightDigestSlugs": [
                "us-electric-ferries-maritime-decarbonization-transit",
                "thames-water-emergency-debt-financing-insolvency-crisis",
                "gullivers-travels-tercentenary-satire-modern-relevance",
                "doordash-instacart-grocery-delivery-merger-antitrust"
            ]
        },
        "2026-10-29": {
            "dateStr": "Thursday October 29 2026",
            "editionLabel": "2026年10月29日 (木) 号 【全12記事・アーカイブ】",
            "tagline": "特集：英原発サイズウェルC巨額国民負担警告・ヴェネツィア潟水没地質解明・英政府備蓄推奨で買い占め・イスラエル総選挙大接戦",
            "topLeadSlug": "uk-sizewell-nuclear-plant-deal-taxpayer-mps-warning",
            "subLeadSlugs": [
                "venice-lagoon-rising-seas-dry-land-submergence",
                "israel-election-results-netanyahu-eisenkot-deadlock",
                "king-charles-commonwealth-summit-slavery-legacy-reparations"
            ],
            "leftDispatches": [
                "uk-emergency-stockpile-advice-bottled-water-food-surge",
                "spain-high-speed-train-crash-investigation-toledo",
                "bafta-trustees-charity-law-free-guest-tickets-scrutiny",
                "bluey-copyright-dispute-abc-australia-one-nation-cartoon"
            ],
            "rightDigestSlugs": [
                "uk-homes-low-interest-loans-solar-heat-pumps",
                "ferritin-face-social-media-claims-iron-deficiency-risks",
                "gen-z-digital-detox-apps-dumbphones-screen-time",
                "rolling-stones-charlie-watts-letter-brian-jones-auction"
            ]
        },
        "2026-10-28": {
            "dateStr": "Wednesday October 28 2026",
            "editionLabel": "2026年10月28日 (水) 号 【全12記事・アーカイブ】",
            "tagline": "特集：スロベニア最高峰トリグラウ氷河完全消滅・マスク氏AI映画Grok酷評・イスラエル総選挙出口調査拮抗・ボルソナロ長男国外脱出情報",
            "topLeadSlug": "slovenia-triglav-glacier-extinction-alpine-climate-crisis",
            "subLeadSlugs": [
                "ai-grok-odyssey-film-reviewers-slate-homer-screensaver",
                "israel-election-exit-polls-netanyahu-coalition-deadlock",
                "brazil-flavio-bolsonaro-flees-country-us-flight-reports"
            ],
            "leftDispatches": [
                "uk-high-court-public-figure-injunction-publication-allegations",
                "ai-copyright-anthropic-elvis-presley-music-lawsuit",
                "volkswagen-audi-us-suv-factory-georgia-tariffs-hedging",
                "uk-labour-cabinet-eu-free-movement-debate-burnham"
            ],
            "rightDigestSlugs": [
                "uk-economy-cutting-red-tape-counterproductive-trope",
                "bank-of-england-interest-rates-monetary-policy-city-forecasts",
                "retail-sector-paternity-leave-expansion-gender-equality",
                "music-sam-fender-stadium-tour-ticket-prices-reformed"
            ]
        },
        "2026-10-27": {
            "dateStr": "Tuesday October 27 2026",
            "editionLabel": "2026年10月27日 (火) 号 【全12記事・アーカイブ】",
            "tagline": "特集：iPhone Duo折りたたみ画面亀裂・ボルソナロ旅券没収・ネタニヤフ先制圧力・中世タペストリー熱狂・南アブドウ園歴史復権",
            "topLeadSlug": "iphone-duo-foldable-handset-display-cracks-hardware",
            "subLeadSlugs": [
                "brazil-supreme-court-flavio-bolsonaro-passport-seizure",
                "israel-netanyahu-military-pressure-iran-election-strategy",
                "bayeux-tapestry-british-museum-youth-culture-pop-hit"
            ],
            "leftDispatches": [
                "stage-michael-gambon-biography-pranks-theatrical-craft",
                "south-africa-vineyards-slavery-legacy-land-reclamation",
                "uk-apprenticeship-funding-overhaul-youth-jobs-crisis-neet",
                "uk-foreign-aid-budget-shortfall-gni-target-missed"
            ],
            "rightDigestSlugs": [
                "astronomy-starwatch-pegasus-great-square-celestial-navigation",
                "england-ethnic-minorities-breast-cancer-screening-disparities",
                "manchester-burnham-homelessness-funding-rough-sleeping-budget",
                "france-macron-vandals-pay-law-protest-rights-democracy"
            ]
        },
        "2026-10-26": {
            "dateStr": "Monday October 26 2026",
            "editionLabel": "2026年10月26日 (月) 号 【全12記事・アーカイブ】",
            "tagline": "特集：セルビア総選挙で学生主導派大勝・ブラジル大統領選決選投票・古代ローマ変色ガラスナノ技術・AI学習と創作者補償制度",
            "topLeadSlug": "serbian-election-vucic-concedes-defeat-student-movement",
            "subLeadSlugs": [
                "brazil-presidential-runoff-lula-flavio-bolsonaro-polarization",
                "ancient-roman-colour-changing-glass-nanotechnology-rediscovered",
                "ai-copyright-training-data-smart-fund-creators-compensation"
            ],
            "leftDispatches": [
                "un-secretary-general-race-emirati-diplomat-lana-nusseibeh",
                "venezuela-opposition-leader-machado-returns-democratic-transition",
                "uk-datacentre-power-water-strain-public-protest-risk",
                "australian-climate-data-scrutiny-bom-temperature-records"
            ],
            "rightDigestSlugs": [
                "ten-days-shake-democratic-norms-four-continents-elections",
                "uk-government-be-ready-emergency-stockpile-campaign",
                "medievalcore-youth-culture-lime-bike-jousts-subversion",
                "kimi-antonelli-f1-us-grand-prix-mercedes-youngest-champion"
            ]
        },
        "2026-10-25": {
            "dateStr": "Sunday October 25 2026",
            "editionLabel": "2026年10月25日 (日) 号 【全12記事・アーカイブ】",
            "tagline": "特集：全島消灯で渡り鳥を救う島・プロ選手のAI分身ライセンス・新鴨緑江大橋と中朝関係・英生活費危機と新予算案",
            "topLeadSlug": "corvo-island-blackout-rescue-fledgling-seabirds-light-pollution",
            "subLeadSlugs": [
                "synthetic-twins-athletes-licensing-ai-clones-commercial-rights",
                "kim-jong-un-crosses-new-yalu-bridge-china-diplomacy",
                "traintok-trend-transit-workers-viral-rail-enthusiasm"
            ],
            "leftDispatches": [
                "france-nationwide-protests-education-budget-police-tensions",
                "california-justice-department-noncitizen-voting-dispute",
                "icc-prosecutors-defy-us-sanctions-international-justice",
                "childrens-laureates-donate-royalties-sally-rooney-solidarity"
            ],
            "rightDigestSlugs": [
                "stephen-fry-sherlock-holmes-literature-cultural-influence",
                "uk-cabinet-rift-rosebank-oilfield-fossil-fuel-licensing",
                "who-global-pandemic-agreement-pathogen-sharing-delay",
                "uk-budget-cost-of-living-crisis-fiscal-headroom"
            ]
        },
        "2026-10-24": {
            "dateStr": "Saturday October 24 2026",
            "editionLabel": "2026年10月24日 (土) 号 【全12記事・アーカイブ】",
            "tagline": "特集：フィンランド子犬24時間生中継・抗肥満薬とパブビール消費減少・海岸浸食と市民科学・英オンライン安全法と子どもの保護",
            "topLeadSlug": "finnish-24-hour-puppy-livestream-tv-hit",
            "subLeadSlugs": [
                "weight-loss-drugs-beer-sales-heineken-pubs",
                "citizen-science-tracking-global-coastal-erosion",
                "uk-children-social-media-harm-ofcom-online-safety-act"
            ],
            "leftDispatches": [
                "telegraph-job-cuts-ai-powered-newsroom-transformation",
                "historic-england-oldest-surviving-inns-archaeology",
                "james-bond-casting-emotional-audition-rigor",
                "glacier-retreat-western-mountains-hydrological-crisis"
            ],
            "rightDigestSlugs": [
                "ukraine-starlink-satellite-network-battlefield-vulnerabilities",
                "deepfake-election-video-spain-digital-disinformation",
                "winter-energy-price-disparity-britain-household-strain",
                "storm-austen-south-west-england-power-grid-disruption"
            ]
        },
        "2026-10-23": {
            "dateStr": "Friday October 23 2026",
            "editionLabel": "2026年10月23日 (金) 号 【全12記事・アーカイブ】",
            "tagline": "特集：バナナ絶滅危機への遺伝子工学・シャモンダウイルス初ヒト感染・ボゴン蛾の奇跡的復活・COP17自然保護基金と製薬業界",
            "topLeadSlug": "scientists-race-save-bananas-panama-disease-extinction",
            "subLeadSlugs": [
                "shamonda-virus-detected-human-first-time-france-zoonosis",
                "bogong-moth-population-recovery-alpine-ecosystem",
                "cop17-conservation-fund-pharmaceutical-free-riding-nature"
            ],
            "leftDispatches": [
                "finland-google-fells-trees-ai-datacentre-environmental-backlash",
                "thousands-butterflies-flourish-restored-sussex-farmland-rewilding",
                "canadian-publisher-ends-ties-author-alleged-ai-novel-use",
                "millions-exploit-attempts-target-php-flaw-global-cyber-defense"
            ],
            "rightDigestSlugs": [
                "australia-nominates-astronaut-katherine-bennell-pegg-space-station",
                "canada-alberta-migrant-workers-rights-restrictions-controversy",
                "child-health-england-nhs-waiting-times-surge-pediatric-crisis",
                "airbnb-bans-excessive-guest-chores-global-hospitality-standards"
            ]
        },
        "2026-10-22": {
            "dateStr": "Thursday October 22 2026",
            "editionLabel": "2026年10月22日 (木) 号 【全12記事・アーカイブ】",
            "tagline": "特集：オランウータンの笑い声選好・加齢と知識統合型創造性・PHP基盤脆弱性・国連4年18%排出削減警告",
            "topLeadSlug": "orangutans-prefer-food-laughter-sounds-study",
            "subLeadSlugs": [
                "creativity-aging-cognitive-flexibility-knowledge-synthesis",
                "critical-php-vulnerability-triggers-global-website-shutdowns",
                "un-warns-emissions-must-fall-eighteen-percent-in-four-years"
            ],
            "leftDispatches": [
                "bad-apple-effect-social-contagion-rule-breaking-study",
                "svalbard-village-confronts-rapid-arctic-heating-permafrost",
                "taiwan-indicts-cross-border-plot-targeting-political-satirist",
                "trapped-shark-in-busan-canal-freed-after-citizen-vigil"
            ],
            "rightDigestSlugs": [
                "literary-prize-books-co-written-with-ai-launched",
                "music-fans-reject-synthetic-ai-tracks-human-authenticity",
                "penicillin-allergy-misdiagnosis-strains-antibiotic-stewardship",
                "nsw-legalizes-human-composting-green-burial-bioethics"
            ]
        },
        "2026-10-21": {
            "dateStr": "Wednesday October 21 2026",
            "editionLabel": "2026年10月21日 (水) 号 【全12記事・アーカイブ】",
            "tagline": "特集：国連IPCC第7次報告書延期・北極永久凍土融解と水道水重金属・北海ガス田再承認・NATO黒海監視ドローン",
            "topLeadSlug": "ipcc-seventh-assessment-report-delay-climate-diplomacy",
            "subLeadSlugs": [
                "arctic-permafrost-thaw-toxic-metals-drinking-water",
                "jackdaw-north-sea-gas-field-approval-climate-litigation",
                "nato-black-sea-maritime-surveillance-grain-corridor"
            ],
            "leftDispatches": [
                "ai-workplace-limitations-human-judgment-ethics",
                "ai-synthetic-bioweapons-threat-global-security",
                "australia-eu-free-trade-agreement-agricultural-tariffs",
                "guinea-bissau-vaccine-trial-raid-global-health-ethics"
            ],
            "rightDigestSlugs": [
                "theranos-corporate-fraud-streaming-viewership-surge",
                "myanmar-aung-san-suu-kyi-diplomatic-royal-gift",
                "us-midterm-elections-voter-sentiment-economic-anxiety",
                "southern-europe-youth-protests-housing-affordability"
            ]
        },
        "2026-10-20": {
            "dateStr": "Tuesday October 20 2026",
            "editionLabel": "2026年10月20日 (火) 号 【全12記事・アーカイブ】",
            "tagline": "特集：迷惑インフルエンサー撮影規制・図書館に黒クマ迷入・オリオン座流星群極大・海鳥V字回復の奇跡",
            "topLeadSlug": "social-media-influencer-photography-bans-hospitality-tourism",
            "subLeadSlugs": [
                "black-bear-wanders-california-public-library",
                "orionid-meteor-shower-peaks-halley-comet-debris",
                "seabird-population-recovery-solent-avian-flu"
            ],
            "leftDispatches": [
                "urban-air-pollution-health-inequality-inquiry",
                "britain-eu-security-pact-geopolitical-realignment",
                "french-civil-unrest-policing-tactics-scrutiny",
                "aviation-accessibility-statutory-safeguards-disabled-passengers"
            ],
            "rightDigestSlugs": [
                "corporate-profit-warnings-energy-shocks-supply-chains",
                "rural-maternity-units-staffing-crisis-nhs",
                "austrian-heirloom-apple-orchards-biodiversity-revival",
                "documentary-cinema-modern-corporate-fraud-spectacle"
            ]
        },
        "2026-10-19": {
            "dateStr": "Monday October 19 2026",
            "editionLabel": "2026年10月19日 (月) 号 【全12記事・アーカイブ】",
            "tagline": "特集：ガボン聖なる植物イボガと先住権・住宅断熱とヒートポンプ光熱費削減・刑務所過密と更生危機・欧州主要都市住宅デモ",
            "topLeadSlug": "gabon-iboga-sacred-plant-addiction-treatment-biopiracy",
            "subLeadSlugs": [
                "heat-pumps-building-insulation-energy-transition-study",
                "penal-reform-prison-overcrowding-rehabilitation-barriers",
                "european-housing-crisis-short-term-rentals-unrest"
            ],
            "leftDispatches": [
                "public-transit-acoustic-etiquette-civic-campaign",
                "world-bank-ai-governance-developing-economies",
                "industrial-energy-tariffs-green-steelmaking-subsidies",
                "iot-botnet-cyber-threats-financial-clearing-houses"
            ],
            "rightDigestSlugs": [
                "climate-communication-fatalism-constructive-agency",
                "sarah-forbes-bonetta-biography-victorian-empire",
                "afrobeats-performance-culture-lagos-hype-phenomenon",
                "australian-literature-tim-winton-national-canon"
            ]
        },
        "2026-10-18": {
            "dateStr": "Sunday October 18 2026",
            "editionLabel": "2026年10月18日 (日) 号 【全12記事・アーカイブ】",
            "tagline": "特集：JAXA火星衛星フォボス探査MMX・腸内難病血液バイオマーカー早期予測・職場猛暑保護・サルデーニャ長寿の秘密",
            "topLeadSlug": "japan-jaxa-mmx-phobos-sample-return-mission",
            "subLeadSlugs": [
                "inflammatory-bowel-disease-blood-biomarkers-early-prediction",
                "occupational-heat-stress-statutory-workplace-protections",
                "sardinian-blue-zone-female-centenarians-longevity"
            ],
            "leftDispatches": [
                "youth-unemployment-neet-welfare-reform-review",
                "epa-pfas-forever-chemicals-regulatory-backtrack",
                "non-consensual-deepfakes-criminalization-european-parliament",
                "uk-eu-cross-border-law-enforcement-pact"
            ],
            "rightDigestSlugs": [
                "shakespeare-authorship-edward-iii-computational-stylistics",
                "medieval-romance-origins-modern-fantasy-literature",
                "wikipedia-human-curation-ai-content-pollution",
                "autonomous-ai-worms-cybersecurity-vulnerabilities"
            ]
        },
        "2026-10-17": {
            "dateStr": "Saturday October 17 2026",
            "editionLabel": "2026年10月17日 (土) 号 【全12記事・アーカイブ】",
            "tagline": "特集：ニシツノメドリ海洋温暖化適応・養蜂ミツバチと野生ハナバチ競合・若者雇用見習い税改革・メキシコ巨大ハリケーン",
            "topLeadSlug": "puffin-seabird-climate-resilience-hope",
            "subLeadSlugs": [
                "honeybees-competition-wild-pollinators-biodiversity",
                "workforce-retraining-youth-apprenticeships-levy",
                "hurricane-trudy-pacific-coastal-resilience"
            ],
            "leftDispatches": [
                "nhs-medical-records-privacy-breach-dismissals",
                "us-corporate-lobbying-eu-deforestation-regulation",
                "nhs-hospital-trusts-reject-palantir-data-platform",
                "oecd-warns-populist-economic-policies-cost-of-living"
            ],
            "rightDigestSlugs": [
                "isabel-allende-premio-planeta-pseudonym",
                "as-byatt-literary-archive-british-library",
                "bespoke-coachbuilding-luxury-automotive-craftsmanship",
                "uk-ai-safety-institute-counter-extremism-testing"
            ]
        },
        "2026-10-16": {
            "dateStr": "Friday October 16 2026",
            "editionLabel": "2026年10月16日 (金) 号 【全12記事・アーカイブ】",
            "tagline": "特集：世界計量会議「うるう秒」廃止とうるう時導入・シャニダール洞窟旧人類投槍・イングランド6地域深刻干ばつ宣言",
            "topLeadSlug": "leap-second-abolition-leap-hour",
            "subLeadSlugs": [
                "neanderthal-shanidar-spear-trauma",
                "england-six-regions-severe-drought-water-crisis",
                "indonesia-wildfire-haze-dry-ice-cloud-seeding"
            ],
            "leftDispatches": [
                "made-in-europe-green-subsidies-uk-accord",
                "brazil-statutory-workweek-reduction-forty-hours",
                "zero-click-spyware-digital-advertising-exploitation",
                "sand-tiger-shark-conservation-public-aquariums"
            ],
            "rightDigestSlugs": [
                "uk-chancellor-bank-windfall-tax-fiscal-consolidation",
                "the-floating-world-art-market-capitalism-ethics",
                "national-digital-sovereignty-cloud-infrastructure",
                "satellite-constellation-dual-use-defence-dispute"
            ]
        },
        "2026-10-15": {
            "dateStr": "Thursday October 15 2026",
            "editionLabel": "2026年10月15日 (木) 号 【全12記事・アーカイブ】",
            "tagline": "特集：【過去の基礎論文解説】AlphaFold 3生体分子予測・【過去のニュース深掘り】英学校スマホ禁止＆欧州再エネ逆転・音声重視の言語習得法",
            "topLeadSlug": "alphafold-3-biomolecular-structure-prediction",
            "subLeadSlugs": [
                "phonetic-focus-foreign-language-acquisition",
                "england-school-chain-phone-free-policy",
                "renewables-overtake-fossil-fuels-eu-electricity"
            ],
            "leftDispatches": [
                "four-day-workweek-uk-trial-permanent",
                "eu-ai-act-consumer-rights-enforcement",
                "mont-blanc-glacier-melt-elevation-loss",
                "smart-glasses-parliament-privacy-controversy"
            ],
            "rightDigestSlugs": [
                "us-newspapers-openai-copyright-lawsuit",
                "orbital-samantha-harvey-booker-prize",
                "gen-z-physical-books-library-renaissance",
                "england-organic-farming-expansion-target"
            ]
        },
        "2026-10-14": {
            "dateStr": "Wednesday October 14 2026",
            "editionLabel": "2026年10月14日 (水) 号 【全30記事・アーカイブ】",
            "tagline": "特集：全固体ナトリウムイオン電池革新・WTO電子商取引恒久化・デジタル遺産パスワード開示最高裁・地方交通地域通貨連携",
            "topLeadSlug": "solid-state-sodium-ion-battery-breakthrough",
            "subLeadSlugs": [
                "wto-electronic-commerce-moratorium-negotiations",
                "supreme-court-probate-digital-asset-passwords",
                "local-train-revitalization-community-tourism-passes"
            ],
            "leftDispatches": [
                "crispr-epigenetic-silencing-chronic-pain",
                "school-attendance-counseling-vr-classrooms",
                "iaea-small-modular-reactor-safety-standards",
                "digital-nostalgia-analog-media-generation-z"
            ],
            "rightDigestSlugs": [
                "exoplanet-atmospheric-carbon-biosignature-jwst",
                "ocean-acidification-deepwater-coral-calcification",
                "neuromorphic-spiking-chips-edge-ai-robotics",
                "elderly-volunteer-childcare-intergenerational-community",
                "un-global-water-security-transboundary-aquifers",
                "personal-information-protection-generative-model-training",
                "flexible-graphene-audio-transducers-smart-jackets"
            ]
        },
        "2026-10-13": {
            "dateStr": "Tuesday October 13 2026",
            "editionLabel": "2026年10月13日 (火) 号 【全30記事・アーカイブ】",
            "tagline": "特集：CO2固定化人工合成細菌・国連生物多様性枠組・テレワーク労働者性最高裁審理・超高齢社会歩行者空間設計",
            "topLeadSlug": "synthetic-biology-co2-eating-bacteria-enzymes",
            "subLeadSlugs": [
                "un-cop16-biodiversity-fund-cali-framework",
                "supreme-court-worker-classification-remote-telecommuters",
                "elderly-pedestrian-traffic-safety-urban-redesign"
            ],
            "leftDispatches": [
                "alzheimers-blood-biomarker-early-detection",
                "youth-mental-health-smartphone-ban-boarding-schools",
                "eu-ai-act-high-risk-algorithm-enforcement",
                "philosophical-ethics-deepfake-historical-figures"
            ],
            "rightDigestSlugs": [
                "perovskite-silicon-tandem-solar-efficiency-record",
                "antarctic-ice-shelf-subglacial-meltwater-dynamics",
                "quantum-dot-infrared-imaging-cancer-margins",
                "regional-revitalization-telework-subsidies-families",
                "indo-pacific-subsea-telecom-cable-redundancy",
                "consumer-protection-digital-will-asset-inheritance",
                "neural-interface-earbuds-brainwave-music-curation"
            ]
        },
        "2026-10-11": {
            "dateStr": "Sunday October 11 2026",
            "editionLabel": "2026年10月11日 (日) 号 【全30記事・アーカイブ】",
            "tagline": "特集：JWST初期宇宙ブラックホール解明・国連気候安全保障決議・G20最低法人税率・SNS迅速開示最高裁判決",
            "topLeadSlug": "james-webb-early-universe-supermassive-black-holes",
            "subLeadSlugs": [
                "unsc-climate-security-conflict-refugee-nexus",
                "g20-pillar-two-global-minimum-corporate-tax",
                "supreme-court-sns-slander-speedy-disclosure-ruling"
            ],
            "leftDispatches": [
                "autonomous-bus-pilot-aging-rural-towns",
                "personalized-mrna-cancer-vaccine-phase3",
                "rural-kabuki-digital-archive-vr-preservation",
                "micro-fluidic-haptic-controllers-handheld-gaming"
            ],
            "rightDigestSlugs": [
                "fusion-high-temperature-superconducting-magnets",
                "deep-sea-microplastics-thermohaline-plankton-flux",
                "inquiry-based-learning-university-admissions",
                "arctic-council-sea-ice-shipping-environmental-accord",
                "ai-voice-likeness-right-of-publicity-precedent",
                "attention-economy-philosophical-critique-ethics",
                "museum-spatial-ar-smartglasses-exhibits"
            ]
        },
        "2026-10-10": {
            "dateStr": "Saturday October 10 2026",
            "editionLabel": "2026年10月10日 (土) 号 【全30記事・フルアーカイブ】",
            "tagline": "特集：ノーベル化学賞硤合教授・坂口特任教授免疫革新・AIデータセンター・食料品消費税減税",
            "topLeadSlug": "soai-reaction-nobel-chemistry",
            "subLeadSlugs": [
                "regulatory-t-cells-nobel-breakthrough",
                "food-sales-tax-cut-income-benefits",
                "ukraine-drone-strike-yandex-ai-datacenter"
            ],
            "leftDispatches": [
                "supreme-court-sheet-music-piracy-ruling",
                "japan-icc-sanctions-rule-of-law",
                "pnas-ai-biodiversity-monitoring",
                "kyocera-ceramic-coating-vacuum-tumblers"
            ],
            "rightDigestSlugs": [
                "wwf-living-planet-biodiversity-collapse",
                "commercial-fusion-reactor-engineering",
                "dementia-smart-home-minder-system",
                "white-house-press-secretary-zacharias",
                "cop31-antalya-climate-finance-negotiations",
                "okinawa-assembly-sofa-revision-resolution",
                "tateyama-shugendo-faith-cinema"
            ]
        },
        "2026-10-09": {
            "dateStr": "Friday October 9 2026",
            "editionLabel": "2026年10月9日 (金) 号 【全30記事・フルアーカイブ】",
            "tagline": "特集：ノーベル物理学賞AI基盤・ラピダス半導体・全固体電池・同性婚最高裁審理",
            "topLeadSlug": "nobel-physics-hopfield-hinton-machine-learning",
            "subLeadSlugs": [
                "japan-semiconductor-revival-rapidus",
                "solid-state-battery-ev-commercial-trial",
                "supreme-court-same-sex-marriage-constitution"
            ],
            "leftDispatches": [
                "asean-summit-vientiane-south-china-sea-code",
                "traditional-sake-unesco-intangible-cultural-heritage",
                "cloud-gaming-latency-low-earth-orbit-satellite",
                "dual-earner-childcare-leave-wage-replacement"
            ],
            "rightDigestSlugs": [
                "generative-ai-fair-use-copyright-lawsuit",
                "eu-carbon-border-adjustment-mechanism-cbam",
                "algorithmic-pricing-antitrust-collusion",
                "solitude-vs-loneliness-philosophy-existentialism",
                "virtual-production-led-volume-filmmaking",
                "digital-detox-camps-youth-neuroplasticity",
                "archaeological-lidar-maya-civilization-discovery"
            ]
        },
        "2026-10-08": {
            "dateStr": "Thursday October 8 2026",
            "editionLabel": "2026年10月8日 (木) 号 【全30記事・アーカイブ】",
            "tagline": "特集：重要鉱物地政学と脱炭素サプライチェーン・デジタル時代のストア派哲学",
            "topLeadSlug": "critical-minerals-geopolitics",
            "subLeadSlugs": ["stoic-philosophy-digital-age", "mediterranean-marine-heatwaves"],
            "leftDispatches": ["psychology-casual-encounters", "air-defence-shield", "colorectal-cancer-under-50s"],
            "rightDigestSlugs": ["headphones-in-public", "clarkson-business-red-tape", "inheritance-tax-reform-debate", "ai-pediatric-diagnosis-consent"]
        },
        "2026-10-07": {
            "dateStr": "Wednesday October 7 2026",
            "editionLabel": "2026年10月7日 (水) 号 【全30記事・アーカイブ】",
            "tagline": "特集：偶発的日常交流の心理学と社会的幸福・北極海航路と国連海洋法条約",
            "topLeadSlug": "psychology-casual-encounters",
            "subLeadSlugs": ["arctic-sea-route-unclos", "generative-ai-paleontology"],
            "leftDispatches": ["critical-minerals-geopolitics", "royal-security-judicial-review", "raf-fairford-bomber-redeployment"],
            "rightDigestSlugs": ["headphones-in-public", "stoic-philosophy-digital-age", "colorectal-cancer-under-50s", "air-defence-shield"]
        },
        "2026-10-06": {
            "dateStr": "Tuesday October 6 2026",
            "editionLabel": "2026年10月6日 (火) 号 【バックナンバー】",
            "tagline": "特集：公共空間のイヤホン論争と都市の孤独・偶発的出会いの心理学",
            "topLeadSlug": "headphones-in-public",
            "subLeadSlugs": ["jeffrey-archer-obituary", "royal-security-judicial-review"],
            "leftDispatches": ["air-defence-shield", "colorectal-cancer-under-50s", "raf-fairford-bomber-redeployment"],
            "rightDigestSlugs": ["clarkson-business-red-tape", "inheritance-tax-reform-debate", "ai-pediatric-diagnosis-consent", "mediterranean-marine-heatwaves"]
        },
        "2026-10-05": {
            "dateStr": "Monday October 5 2026",
            "editionLabel": "2026年10月5日 (月) 号 【バックナンバー】",
            "tagline": "特集：英国100億ポンド防衛シールド審議と司法審査・王室警護裁量",
            "topLeadSlug": "air-defence-shield",
            "subLeadSlugs": ["royal-security-judicial-review", "clarkson-business-red-tape"],
            "leftDispatches": ["headphones-in-public", "inheritance-tax-reform-debate", "mediterranean-marine-heatwaves"],
            "rightDigestSlugs": ["jeffrey-archer-obituary", "ai-pediatric-diagnosis-consent", "colorectal-cancer-under-50s", "raf-fairford-bomber-redeployment"]
        },
        "2026-10-04": {
            "dateStr": "Sunday October 4 2026",
            "editionLabel": "2026年10月4日 (日) 号 【バックナンバー】",
            "tagline": "特集：50歳未満の大腸がん世界的急増と地中海深海熱波の生体ストレス",
            "topLeadSlug": "colorectal-cancer-under-50s",
            "subLeadSlugs": ["mediterranean-marine-heatwaves", "generative-ai-paleontology"],
            "leftDispatches": ["ai-pediatric-diagnosis-consent", "psychology-casual-encounters", "inheritance-tax-reform-debate"],
            "rightDigestSlugs": ["headphones-in-public", "air-defence-shield", "clarkson-business-red-tape", "jeffrey-archer-obituary"]
        },
        "2026-10-03": {
            "dateStr": "Saturday October 3 2026",
            "editionLabel": "2026年10月3日 (土) 号 【バックナンバー】",
            "tagline": "特集：小児AI診断の親同意権と古生物学における生成ニューラルネットワーク",
            "topLeadSlug": "ai-pediatric-diagnosis-consent",
            "subLeadSlugs": ["generative-ai-paleontology", "royal-security-judicial-review"],
            "leftDispatches": ["clarkson-business-red-tape", "colorectal-cancer-under-50s", "jeffrey-archer-obituary"],
            "rightDigestSlugs": ["headphones-in-public", "mediterranean-marine-heatwaves", "psychology-casual-encounters", "inheritance-tax-reform-debate"]
        },
        "2026-10-02": {
            "dateStr": "Friday October 2 2026",
            "editionLabel": "2026年10月2日 (金) 号 【バックナンバー】",
            "tagline": "特集：相続税改革と世代間格差の政治哲学・クラークソン英起業規制論",
            "topLeadSlug": "inheritance-tax-reform-debate",
            "subLeadSlugs": ["clarkson-business-red-tape", "psychology-casual-encounters"],
            "leftDispatches": ["raf-fairford-bomber-redeployment", "royal-security-judicial-review", "generative-ai-paleontology"],
            "rightDigestSlugs": ["air-defence-shield", "colorectal-cancer-under-50s", "headphones-in-public", "ai-pediatric-diagnosis-consent"]
        },
        "2026-10-01": {
            "dateStr": "Thursday October 1 2026",
            "editionLabel": "2026年10月1日 (木) 号 【創刊バックナンバー】",
            "tagline": "特集：フェアフォード米戦略爆撃機再配置とジェフリー・アーチャー氏追悼",
            "topLeadSlug": "raf-fairford-bomber-redeployment",
            "subLeadSlugs": ["jeffrey-archer-obituary", "generative-ai-paleontology"],
            "leftDispatches": ["air-defence-shield", "inheritance-tax-reform-debate", "mediterranean-marine-heatwaves"],
            "rightDigestSlugs": ["clarkson-business-red-tape", "psychology-casual-encounters", "royal-security-judicial-review", "headphones-in-public"]
        }
    }

    js_content = f"""// THE ACADEMIC TIMES - Master Portal Data & Media Literacy Knowledge Base
// Contains all {len(articles_list)} articles, daily editions, and high-school media literacy references.

const MEDIA_RESOURCES = {json.dumps(MEDIA_RESOURCES, ensure_ascii=False, indent=2)};

const ARTICLES = {json.dumps(articles_list, ensure_ascii=False, indent=2)};

const ALL_ARTICLES = ARTICLES;

const EDITIONS = {json.dumps(editions_dict, ensure_ascii=False, indent=2)};
"""

    out_file = os.path.join(JS_DIR, "portal-data.js")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(js_content)
    print(f"[OK] Generated {out_file} with {len(articles_list)} articles across {len(editions_dict)} editions.")

if __name__ == "__main__":
    build_portal_data()
