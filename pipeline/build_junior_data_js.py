# -*- coding: utf-8 -*-
"""
Generates news_portal/junior/js/junior-data.js
Contains all 15 Junior articles, daily edition mappings, and high-school study/media guides.
"""

import os
import json
import re
from junior_articles_data import JUNIOR_ARTICLES

PORTAL_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
JUNIOR_JS_DIR = os.path.join(PORTAL_DIR, "junior", "js")
os.makedirs(JUNIOR_JS_DIR, exist_ok=True)

DATE_MAP = {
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

MEDIA_KEY_MAP = {
    "soai-reaction-nobel-chemistry": "jiji",
    "regulatory-t-cells-nobel-breakthrough": "jiji",
    "smart-glasses-ai-privacy": "getnews",
    "japan-semiconductor-revival-rapidus": "jiji",
    "digital-school-backpack-reform": "yahoo",
    "esports-highschool-education": "getnews",
    "global-plastics-treaty-negotiations": "jiji",
    "cashless-society-local-bus-crisis": "yahoo",
    "perovskite-solar-cells-commercialization": "jiji",
    "space-debris-corporate-liability": "ft",
    "handwriting-cognitive-benefits": "time",
    "remote-work-suburban-revitalization": "yahoo",
    "ai-music-copyright-royalties": "getnews",
    "ai-energy-nuclear-data-centers": "reuters",
    "headphones-in-public": "time",
    "colorectal-cancer-under-50s": "nature",
    "psychology-casual-encounters": "the-conversation",
    "air-defence-shield": "the-times",
    "critical-minerals-geopolitics": "ft",
    "jeffrey-archer-obituary": "the-guardian",
    "stoic-philosophy-digital-age": "time",
    "generative-ai-paleontology": "science-mag",
    "mediterranean-marine-heatwaves": "nature",
    "clarkson-business-red-tape": "ft",
    "inheritance-tax-reform-debate": "ft",
    "ai-pediatric-diagnosis-consent": "the-guardian",
    "royal-security-judicial-review": "the-times",
    "arctic-sea-route-unclos": "the-times",
    "raf-fairford-bomber-redeployment": "reuters"
}

EDITIONS_DATA = {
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
        "tagline": "特集：NASAスウィフト望遠鏡復活・ヒントン教授のAI警告・米中間選挙・工場の冷蔵庫サイバー攻撃・今年のことばMogging",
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
        "tagline": "特集：明け方の金星と三日月・ロバと雄牛の友情・北極の寒波・豪州SNS禁止令の裁判",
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
        "tagline": "特集：半世紀ぶりツチハンミョウ再発見・巨額AI投資への懸念・北欧データセンター森林伐採・ロンドン自動運転タクシー規制",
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
        "tagline": "特集：野鳥共生農法の大成功・野生動植物取引の実態・ギリシャトルコ大洪水警報・英水質汚染深刻化",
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
        "tagline": "特集：海鳥の時差ボケ航法・職場の給与開示権・チョコの形をめぐる裁判・レコードやCDの復活",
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
        "tagline": "特集：巨大原発の建設費と国民負担・海に沈んだ古代ヴェネツィア・備蓄騒動と買い占め・イスラエル選挙の大接戦",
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
        "tagline": "特集：アルプス最高峰トリグラウ氷河の消滅・AI映画Grokへの酷評・イスラエル選挙の大接戦・エルヴィス楽曲AI訴訟",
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
        "tagline": "特集：iPhone折りたたみ画面ヒビ割れ・ボルソナロ旅券没収・ネタニヤフ先制圧力・中世タペストリー人気・南アブドウ園の歴史",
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
        "tagline": "特集：セルビアの歴史的選挙と学生の力・ブラジル大統領選・古代ローマの変色ガラス・中世ごっこの大流行",
        "topLeadSlug": "serbian-election-vucic-concedes-defeat-student-movement",
        "subLeadSlugs": ["brazil-presidential-runoff-lula-flavio-bolsonaro-polarization", "ancient-roman-colour-changing-glass-nanotechnology-rediscovered", "ai-copyright-training-data-smart-fund-creators-compensation"],
        "leftDispatches": ["un-secretary-general-race-emirati-diplomat-lana-nusseibeh", "venezuela-opposition-leader-machado-returns-democratic-transition", "uk-datacentre-power-water-strain-public-protest-risk", "australian-climate-data-scrutiny-bom-temperature-records"],
        "rightDigestSlugs": ["ten-days-shake-democratic-norms-four-continents-elections", "uk-government-be-ready-emergency-stockpile-campaign", "medievalcore-youth-culture-lime-bike-jousts-subversion", "kimi-antonelli-f1-us-grand-prix-mercedes-youngest-champion"]
    },
    "2026-10-25": {
        "dateStr": "Sunday October 25 2026",
        "editionLabel": "2026年10月25日 (日) 号 【全12記事・アーカイブ】",
        "tagline": "特集：全島消灯で渡り鳥を救う島・プロ選手のAI分身・中朝国境大橋の開通と世界情勢",
        "topLeadSlug": "corvo-island-blackout-rescue-fledgling-seabirds-light-pollution",
        "subLeadSlugs": ["synthetic-twins-athletes-licensing-ai-clones-commercial-rights", "kim-jong-un-crosses-new-yalu-bridge-china-diplomacy", "traintok-trend-transit-workers-viral-rail-enthusiasm"],
        "leftDispatches": ["france-nationwide-protests-education-budget-police-tensions", "california-justice-department-noncitizen-voting-dispute", "icc-prosecutors-defy-us-sanctions-international-justice", "childrens-laureates-donate-royalties-sally-rooney-solidarity"],
        "rightDigestSlugs": ["stephen-fry-sherlock-holmes-literature-cultural-influence", "uk-cabinet-rift-rosebank-oilfield-fossil-fuel-licensing", "who-global-pandemic-agreement-pathogen-sharing-delay", "uk-budget-cost-of-living-crisis-fiscal-headroom"]
    },
    "2026-10-24": {
        "dateStr": "Saturday October 24 2026",
        "editionLabel": "2026年10月24日 (土) 号 【全12記事・アーカイブ】",
        "tagline": "特集：子犬の生中継と健康な暮らし・スマホ写真で守る美しい砂浜",
        "topLeadSlug": "finnish-24-hour-puppy-livestream-tv-hit",
        "subLeadSlugs": ["weight-loss-drugs-beer-sales-heineken-pubs", "citizen-science-tracking-global-coastal-erosion", "uk-children-social-media-harm-ofcom-online-safety-act"],
        "leftDispatches": ["telegraph-job-cuts-ai-powered-newsroom-transformation", "historic-england-oldest-surviving-inns-archaeology", "james-bond-casting-emotional-audition-rigor", "glacier-retreat-western-mountains-hydrological-crisis"],
        "rightDigestSlugs": ["ukraine-starlink-satellite-network-battlefield-vulnerabilities", "deepfake-election-video-spain-digital-disinformation", "winter-energy-price-disparity-britain-household-strain", "storm-austen-south-west-england-power-grid-disruption"]
    },
    "2026-10-23": {
        "dateStr": "Friday October 23 2026",
        "editionLabel": "2026年10月23日 (金) 号 【全12記事・アーカイブ】",
        "tagline": "特集：バナナの危機を救う科学・ボゴン蛾の復活と宇宙飛行士の挑戦",
        "topLeadSlug": "scientists-race-save-bananas-panama-disease-extinction",
        "subLeadSlugs": ["shamonda-virus-detected-human-first-time-france-zoonosis", "bogong-moth-population-recovery-alpine-ecosystem", "cop17-conservation-fund-pharmaceutical-free-riding-nature"],
        "leftDispatches": ["finland-google-fells-trees-ai-datacentre-environmental-backlash", "thousands-butterflies-flourish-restored-sussex-farmland-rewilding", "canadian-publisher-ends-ties-author-alleged-ai-novel-use", "millions-exploit-attempts-target-php-flaw-global-cyber-defense"],
        "rightDigestSlugs": ["australia-nominates-astronaut-katherine-bennell-pegg-space-station", "canada-alberta-migrant-workers-rights-restrictions-controversy", "child-health-england-nhs-waiting-times-surge-pediatric-crisis", "airbnb-bans-excessive-guest-chores-global-hospitality-standards"]
    },
    "2026-10-22": {
        "dateStr": "Thursday October 22 2026",
        "editionLabel": "2026年10月22日 (木) 号 【全12記事・アーカイブ】",
        "tagline": "特集：オランウータンの笑い声と大人のひらめき・ネットの安全とサメの救出",
        "topLeadSlug": "orangutans-prefer-food-laughter-sounds-study",
        "subLeadSlugs": ["creativity-aging-cognitive-flexibility-knowledge-synthesis", "critical-php-vulnerability-triggers-global-website-shutdowns", "un-warns-emissions-must-fall-eighteen-percent-in-four-years"],
        "leftDispatches": ["bad-apple-effect-social-contagion-rule-breaking-study", "svalbard-village-confronts-rapid-arctic-heating-permafrost", "taiwan-indicts-cross-border-plot-targeting-political-satirist", "trapped-shark-in-busan-canal-freed-after-citizen-vigil"],
        "rightDigestSlugs": ["literary-prize-books-co-written-with-ai-launched", "music-fans-reject-synthetic-ai-tracks-human-authenticity", "penicillin-allergy-misdiagnosis-strains-antibiotic-stewardship", "nsw-legalizes-human-composting-green-burial-bioethics"]
    },
    "2026-10-21": {
        "dateStr": "Wednesday October 21 2026",
        "editionLabel": "2026年10月21日 (水) 号 【全12記事・アーカイブ】",
        "tagline": "特集：国連IPCC第7次報告書延期・北極永久凍土融解と水道水・北海ガス田再承認・NATO黒海監視ドローン",
        "topLeadSlug": "ipcc-seventh-assessment-report-delay-climate-diplomacy",
        "subLeadSlugs": ["arctic-permafrost-thaw-toxic-metals-drinking-water", "jackdaw-north-sea-gas-field-approval-climate-litigation", "nato-black-sea-maritime-surveillance-grain-corridor"],
        "leftDispatches": ["ai-workplace-limitations-human-judgment-ethics", "ai-synthetic-bioweapons-threat-global-security", "australia-eu-free-trade-agreement-agricultural-tariffs", "guinea-bissau-vaccine-trial-raid-global-health-ethics"],
        "rightDigestSlugs": ["theranos-corporate-fraud-streaming-viewership-surge", "myanmar-aung-san-suu-kyi-diplomatic-royal-gift", "us-midterm-elections-voter-sentiment-economic-anxiety", "southern-europe-youth-protests-housing-affordability"]
    },
    "2026-10-20": {
        "dateStr": "Tuesday October 20 2026",
        "editionLabel": "2026年10月20日 (火) 号 【全12記事・アーカイブ】",
        "tagline": "特集：迷惑インフルエンサー撮影禁止・図書館に迷い込んだ黒クマ・オリオン座流星群・海鳥のV字回復",
        "topLeadSlug": "social-media-influencer-photography-bans-hospitality-tourism",
        "subLeadSlugs": ["black-bear-wanders-california-public-library", "orionid-meteor-shower-peaks-halley-comet-debris", "seabird-population-recovery-solent-avian-flu"],
        "leftDispatches": ["urban-air-pollution-health-inequality-inquiry", "britain-eu-security-pact-geopolitical-realignment", "french-civil-unrest-policing-tactics-scrutiny", "aviation-accessibility-statutory-safeguards-disabled-passengers"],
        "rightDigestSlugs": ["corporate-profit-warnings-energy-shocks-supply-chains", "rural-maternity-units-staffing-crisis-nhs", "austrian-heirloom-apple-orchards-biodiversity-revival", "documentary-cinema-modern-corporate-fraud-spectacle"]
    },
    "2026-10-19": {
        "dateStr": "Monday October 19 2026",
        "editionLabel": "2026年10月19日 (月) 号 【全12記事・アーカイブ】",
        "tagline": "特集：森の秘薬イボガを守れ・住宅断熱と光熱費・やり直すチャンスを支える刑務所教育・リスボンとミラノの住宅デモ",
        "topLeadSlug": "gabon-iboga-sacred-plant-addiction-treatment-biopiracy",
        "subLeadSlugs": ["heat-pumps-building-insulation-energy-transition-study", "penal-reform-prison-overcrowding-rehabilitation-barriers", "european-housing-crisis-short-term-rentals-unrest"],
        "leftDispatches": ["public-transit-acoustic-etiquette-civic-campaign", "world-bank-ai-governance-developing-economies", "industrial-energy-tariffs-green-steelmaking-subsidies", "iot-botnet-cyber-threats-financial-clearing-houses"],
        "rightDigestSlugs": ["climate-communication-fatalism-constructive-agency", "sarah-forbes-bonetta-biography-victorian-empire", "afrobeats-performance-culture-lagos-hype-phenomenon", "australian-literature-tim-winton-national-canon"]
    },
    "2026-10-18": {
        "dateStr": "Sunday October 18 2026",
        "editionLabel": "2026年10月18日 (日) 号 【全12記事・アーカイブ】",
        "tagline": "特集：火星の月フォボス探査MMX・8年前の血液検査で腸の難病発見・職場の熱中症対策・サルデーニャ島の長寿の秘密",
        "topLeadSlug": "japan-jaxa-mmx-phobos-sample-return-mission",
        "subLeadSlugs": ["inflammatory-bowel-disease-blood-biomarkers-early-prediction", "occupational-heat-stress-statutory-workplace-protections", "sardinian-blue-zone-female-centenarians-longevity"],
        "leftDispatches": ["youth-unemployment-neet-welfare-reform-review", "epa-pfas-forever-chemicals-regulatory-backtrack", "non-consensual-deepfakes-criminalization-european-parliament", "uk-eu-cross-border-law-enforcement-pact"],
        "rightDigestSlugs": ["shakespeare-authorship-edward-iii-computational-stylistics", "medieval-romance-origins-modern-fantasy-literature", "wikipedia-human-curation-ai-content-pollution", "autonomous-ai-worms-cybersecurity-vulnerabilities"]
    },
    "2026-10-17": {
        "dateStr": "Saturday October 17 2026",
        "editionLabel": "2026年10月17日 (土) 号 【全12記事・アーカイブ】",
        "tagline": "特集：パフィン鳥の生き抜く力・ミツバチと野生ハナバチ・若者応援の職業訓練・ハリケーンから身を守る防災",
        "topLeadSlug": "puffin-seabird-climate-resilience-hope",
        "subLeadSlugs": ["honeybees-competition-wild-pollinators-biodiversity", "workforce-retraining-youth-apprenticeships-levy", "hurricane-trudy-pacific-coastal-resilience"],
        "leftDispatches": ["nhs-medical-records-privacy-breach-dismissals", "us-corporate-lobbying-eu-deforestation-regulation", "nhs-hospital-trusts-reject-palantir-data-platform", "oecd-warns-populist-economic-policies-cost-of-living"],
        "rightDigestSlugs": ["isabel-allende-premio-planeta-pseudonym", "as-byatt-literary-archive-british-library", "bespoke-coachbuilding-luxury-automotive-craftsmanship", "uk-ai-safety-institute-counter-extremism-testing"]
    },
    "2026-10-16": {
        "dateStr": "Friday October 16 2026",
        "editionLabel": "2026年10月16日 (金) 号 【全12記事・アーカイブ】",
        "tagline": "特集：世界計量会議「うるう秒」廃止とうるう時導入・シャニダール洞窟旧人類投槍・イングランド6地域深刻干ばつ宣言",
        "topLeadSlug": "leap-second-abolition-leap-hour",
        "subLeadSlugs": ["neanderthal-shanidar-spear-trauma", "england-six-regions-severe-drought-water-crisis", "indonesia-wildfire-haze-dry-ice-cloud-seeding"],
        "leftDispatches": ["made-in-europe-green-subsidies-uk-accord", "brazil-statutory-workweek-reduction-forty-hours", "zero-click-spyware-digital-advertising-exploitation", "sand-tiger-shark-conservation-public-aquariums"],
        "rightDigestSlugs": ["uk-chancellor-bank-windfall-tax-fiscal-consolidation", "the-floating-world-art-market-capitalism-ethics", "national-digital-sovereignty-cloud-infrastructure", "satellite-constellation-dual-use-defence-dispute"]
    },
    "2026-10-15": {
        "dateStr": "Thursday October 15 2026",
        "editionLabel": "2026年10月15日 (木) 号 【全12記事・アーカイブ】",
        "tagline": "特集：【過去の基礎論文解説】ノーベル賞AI「AlphaFold 3」・【過去のニュース深掘り】学校のスマホ禁止・英語の音を聞く力・ヨーロッパの自然エネルギー",
        "topLeadSlug": "alphafold-3-biomolecular-structure-prediction",
        "subLeadSlugs": ["phonetic-focus-foreign-language-acquisition", "england-school-chain-phone-free-policy", "renewables-overtake-fossil-fuels-eu-electricity"],
        "leftDispatches": ["four-day-workweek-uk-trial-permanent", "eu-ai-act-consumer-rights-enforcement", "mont-blanc-glacier-melt-elevation-loss", "smart-glasses-parliament-privacy-controversy"],
        "rightDigestSlugs": ["us-newspapers-openai-copyright-lawsuit", "orbital-samantha-harvey-booker-prize", "gen-z-physical-books-library-renaissance", "england-organic-farming-expansion-target"]
    },
    "2026-10-14": {
        "dateStr": "Wednesday October 14 2026",
        "editionLabel": "2026年10月14日 (水) 号 【全30記事・アーカイブ】",
        "tagline": "特集：全固体ナトリウムイオン電池・ネット貿易の世界的ルール・デジタル遺産の行方・観光と地域交通",
        "topLeadSlug": "solid-state-sodium-ion-battery-breakthrough",
        "subLeadSlugs": ["wto-electronic-commerce-moratorium-negotiations", "supreme-court-probate-digital-asset-passwords", "local-train-revitalization-community-tourism-passes"],
        "leftDispatches": ["crispr-epigenetic-silencing-chronic-pain", "school-attendance-counseling-vr-classrooms", "iaea-small-modular-reactor-safety-standards"],
        "rightDigestSlugs": ["digital-nostalgia-analog-media-generation-z", "exoplanet-atmospheric-carbon-biosignature-jwst", "ocean-acidification-deepwater-coral-calcification", "neuromorphic-spiking-chips-edge-ai-robotics"]
    },
    "2026-10-13": {
        "dateStr": "Tuesday October 13 2026",
        "editionLabel": "2026年10月13日 (火) 号 【全30記事・アーカイブ】",
        "tagline": "特集：二酸化炭素を食べる細菌・世界の自然を守る約束・テレワークと働くルール・高齢者にやさしい街づくり",
        "topLeadSlug": "synthetic-biology-co2-eating-bacteria-enzymes",
        "subLeadSlugs": ["un-cop16-biodiversity-fund-cali-framework", "supreme-court-worker-classification-remote-telecommuters", "elderly-pedestrian-traffic-safety-urban-redesign"],
        "leftDispatches": ["alzheimers-blood-biomarker-early-detection", "youth-mental-health-smartphone-ban-boarding-schools", "eu-ai-act-high-risk-algorithm-enforcement"],
        "rightDigestSlugs": ["philosophical-ethics-deepfake-historical-figures", "perovskite-silicon-tandem-solar-efficiency-record", "antarctic-ice-shelf-subglacial-meltwater-dynamics", "quantum-dot-infrared-imaging-cancer-margins"]
    },
    "2026-10-11": {
        "dateStr": "Sunday October 11 2026",
        "editionLabel": "2026年10月11日 (日) 号 【全30記事・アーカイブ】",
        "tagline": "特集：宇宙のブラックホールの謎・気候変動と難民問題・自動運転バス・SNSトラブルの解決ルール",
        "topLeadSlug": "james-webb-early-universe-supermassive-black-holes",
        "subLeadSlugs": ["unsc-climate-security-conflict-refugee-nexus", "g20-pillar-two-global-minimum-corporate-tax", "supreme-court-sns-slander-speedy-disclosure-ruling"],
        "leftDispatches": ["autonomous-bus-pilot-aging-rural-towns", "personalized-mrna-cancer-vaccine-phase3", "rural-kabuki-digital-archive-vr-preservation"],
        "rightDigestSlugs": ["fusion-high-temperature-superconducting-magnets", "deep-sea-microplastics-thermohaline-plankton-flux", "inquiry-based-learning-university-admissions", "micro-fluidic-haptic-controllers-handheld-gaming"]
    },
    "2026-10-10": {
        "dateStr": "Saturday October 10 2026",
        "editionLabel": "2026年10月10日 (土) 号 【全30記事・フルアーカイブ】",
        "tagline": "特集：ノーベル化学賞硤合教授・坂口特任教授免疫革新・AIデータセンター・食料品消費税減税",
        "topLeadSlug": "soai-reaction-nobel-chemistry",
        "subLeadSlugs": ["regulatory-t-cells-nobel-breakthrough", "food-sales-tax-cut-income-benefits", "ukraine-drone-strike-yandex-ai-datacenter"],
        "leftDispatches": ["supreme-court-sheet-music-piracy-ruling", "japan-icc-sanctions-rule-of-law", "pnas-ai-biodiversity-monitoring"],
        "rightDigestSlugs": ["wwf-living-planet-biodiversity-collapse", "commercial-fusion-reactor-engineering", "kyocera-ceramic-coating-vacuum-tumblers", "dementia-smart-home-minder-system"]
    },
    "2026-10-09": {
        "dateStr": "Friday October 9 2026",
        "editionLabel": "2026年10月9日 (金) 号 【全30記事・フルアーカイブ】",
        "tagline": "特集：ノーベル物理学賞AI基盤・ラピダス半導体・全固体電池・同性婚最高裁審理",
        "topLeadSlug": "nobel-physics-hopfield-hinton-machine-learning",
        "subLeadSlugs": ["japan-semiconductor-revival-rapidus", "solid-state-battery-ev-commercial-trial"],
        "leftDispatches": ["asean-summit-vientiane-south-china-sea-code", "traditional-sake-unesco-intangible-cultural-heritage", "cloud-gaming-latency-low-earth-orbit-satellite"],
        "rightDigestSlugs": ["supreme-court-same-sex-marriage-constitution", "dual-earner-childcare-leave-wage-replacement", "generative-ai-fair-use-copyright-lawsuit", "digital-detox-camps-youth-neuroplasticity"]
    },
    "2026-10-08": {
        "dateStr": "Thursday October 8 2026",
        "editionLabel": "2026年10月8日 (木) 号 【バックナンバー】",
        "tagline": "特集：クリーンエネルギーに必要な鉱物の争奪戦とスマホ時代の心の整理",
        "topLeadSlug": "critical-minerals-geopolitics",
        "subLeadSlugs": ["stoic-philosophy-digital-age", "mediterranean-marine-heatwaves"],
        "leftDispatches": ["psychology-casual-encounters", "air-defence-shield", "colorectal-cancer-under-50s"],
        "rightDigestSlugs": ["headphones-in-public", "clarkson-business-red-tape", "inheritance-tax-reform-debate", "ai-pediatric-diagnosis-consent"]
    },
    "2026-10-07": {
        "dateStr": "Wednesday October 7 2026",
        "editionLabel": "2026年10月7日 (水) 号 【バックナンバー】",
        "tagline": "特集：ちょっとした挨拶の魔法と氷が解ける北極海航路のルール",
        "topLeadSlug": "psychology-casual-encounters",
        "subLeadSlugs": ["arctic-sea-route-unclos", "generative-ai-paleontology"],
        "leftDispatches": ["critical-minerals-geopolitics", "royal-security-judicial-review", "raf-fairford-bomber-redeployment"],
        "rightDigestSlugs": ["headphones-in-public", "stoic-philosophy-digital-age", "colorectal-cancer-under-50s", "air-defence-shield"]
    },
    "2026-10-06": {
        "dateStr": "Tuesday October 6 2026",
        "editionLabel": "2026年10月6日 (火) 号 【バックナンバー】",
        "tagline": "特集：静かな時間の力（イヤホン論争）と見知らぬ人への挨拶の魔法",
        "topLeadSlug": "headphones-in-public",
        "subLeadSlugs": ["colorectal-cancer-under-50s", "psychology-casual-encounters"],
        "leftDispatches": ["air-defence-shield", "critical-minerals-geopolitics", "raf-fairford-bomber-redeployment"],
        "rightDigestSlugs": ["clarkson-business-red-tape", "inheritance-tax-reform-debate", "ai-pediatric-diagnosis-consent", "mediterranean-marine-heatwaves"]
    },
    "2026-10-05": {
        "dateStr": "Monday October 5 2026",
        "editionLabel": "2026年10月5日 (月) 号 【バックナンバー】",
        "tagline": "特集：国の空を守る防衛計画と王室警護・お役所ルール論争",
        "topLeadSlug": "air-defence-shield",
        "subLeadSlugs": ["royal-security-judicial-review", "clarkson-business-red-tape"],
        "leftDispatches": ["headphones-in-public", "inheritance-tax-reform-debate", "mediterranean-marine-heatwaves"],
        "rightDigestSlugs": ["jeffrey-archer-obituary", "ai-pediatric-diagnosis-consent", "colorectal-cancer-under-50s", "raf-fairford-bomber-redeployment"]
    },
    "2026-10-04": {
        "dateStr": "Sunday October 4 2026",
        "editionLabel": "2026年10月4日 (日) 号 【バックナンバー】",
        "tagline": "特集：若い世代の病気の謎と地中海の海の温暖化・魚たちの危機",
        "topLeadSlug": "colorectal-cancer-under-50s",
        "subLeadSlugs": ["mediterranean-marine-heatwaves", "generative-ai-paleontology"],
        "leftDispatches": ["ai-pediatric-diagnosis-consent", "psychology-casual-encounters", "inheritance-tax-reform-debate"],
        "rightDigestSlugs": ["headphones-in-public", "air-defence-shield", "clarkson-business-red-tape", "jeffrey-archer-obituary"]
    },
    "2026-10-03": {
        "dateStr": "Saturday October 3 2026",
        "editionLabel": "2026年10月3日 (土) 号 【バックナンバー】",
        "tagline": "特集：子どものAI診断と恐竜の歩き方・氷が解ける北極海航路",
        "topLeadSlug": "ai-pediatric-diagnosis-consent",
        "subLeadSlugs": ["generative-ai-paleontology", "arctic-sea-route-unclos"],
        "leftDispatches": ["clarkson-business-red-tape", "colorectal-cancer-under-50s", "jeffrey-archer-obituary"],
        "rightDigestSlugs": ["headphones-in-public", "mediterranean-marine-heatwaves", "psychology-casual-encounters", "critical-minerals-geopolitics"]
    },
    "2026-10-02": {
        "dateStr": "Friday October 2 2026",
        "editionLabel": "2026年10月2日 (金) 号 【バックナンバー】",
        "tagline": "特集：相続税をめぐる議論と古代ストア哲学・スマホ時代の心の整理",
        "topLeadSlug": "inheritance-tax-reform-debate",
        "subLeadSlugs": ["stoic-philosophy-digital-age", "psychology-casual-encounters"],
        "leftDispatches": ["raf-fairford-bomber-redeployment", "royal-security-judicial-review", "generative-ai-paleontology"],
        "rightDigestSlugs": ["air-defence-shield", "colorectal-cancer-under-50s", "headphones-in-public", "critical-minerals-geopolitics"]
    },
    "2026-10-01": {
        "dateStr": "Thursday October 1 2026",
        "editionLabel": "2026年10月1日 (木) 号 【創刊バックナンバー】",
        "tagline": "特集：ヨーロッパの空の安全とベストセラー作家J・アーチャーの生涯",
        "topLeadSlug": "raf-fairford-bomber-redeployment",
        "subLeadSlugs": ["jeffrey-archer-obituary", "generative-ai-paleontology"],
        "leftDispatches": ["air-defence-shield", "inheritance-tax-reform-debate", "mediterranean-marine-heatwaves"],
        "rightDigestSlugs": ["clarkson-business-red-tape", "psychology-casual-encounters", "royal-security-judicial-review", "critical-minerals-geopolitics"]
    }
}

JUNIOR_STUDY_RESOURCES = [
    {
        "key": "time",
        "title_en": "TIME Magazine",
        "title_ja": "米・オピニオン週刊誌",
        "name": "TIME Magazine (米・オピニオン週刊誌)",
        "badge": "🎯 英検2級・準1級・共通テスト最頻出",
        "point": "日常の習慣（イヤホン、スマホ、睡眠）を題材にしながら、社会の大きな変化を分かりやすく問いかけるエッセイの宝庫です。段落ごとの主張の流れがとてもクリアで、自由英作文のお手本になります。",
        "tip": "各段落の第1文（トピックセンテンス）を拾い読みするだけで、全体の論理展開が掴めるようになります。"
    },
    {
        "key": "the-times",
        "title_en": "The Times",
        "title_ja": "英・本格高級日刊紙",
        "name": "The Times (英・本格高級日刊紙)",
        "badge": "🏛️ 英語の標準スタイル・英検準1級〜",
        "point": "英語圏で最も伝統ある新聞。ルールや法律、社会制度の議論を正確な言葉で伝えます。受動態や関係詞のきれいな構文が多く、高校の文法知識がどう使われているかを実感できます。",
        "tip": "関係代名詞や分詞構文が多用されるため、主語と述語を正確に捉える英文解釈力の強化に最適です。"
    },
    {
        "key": "the-guardian",
        "title_en": "The Guardian",
        "title_ja": "英・国際的リベラル日刊紙",
        "name": "The Guardian (英・国際的リベラル紙)",
        "badge": "🌍 医療倫理・環境問題・人権テーマ",
        "point": "AIと医療、気候変動など、教科書で習うSDGsや現代社会のテーマを深く掘り下げます。登場人物の生の声（インタビュー）が豊富で、会話表現の読解にも役立ちます。",
        "tip": "小論文や自由英作文で問われる『現代社会の論点・背景知識』を英語と日本語の両面から学べます。"
    },
    {
        "key": "nature",
        "title_en": "Nature & Science News",
        "title_ja": "英米・国際総合科学学術誌",
        "name": "Nature & Science News (国際科学誌)",
        "badge": "🔬 理科・生物・環境の入試頻出",
        "point": "「なぜ病気が増えているのか」「海で何が起きているのか」という謎解きの面白さを学べます。図表問題や共通テストの科学パッセージで求められる論理的思考力が身につきます。",
        "tip": "『仮説→実験手法→結果→考察』という理系論文の王道展開パターンを英語で掴むことができます。"
    },
    {
        "key": "jiji",
        "title_en": "Jiji Press",
        "title_ja": "時事通信（国内総合通信社）",
        "name": "Jiji Press (時事通信社)",
        "badge": "🇯🇵 日本の重要ニュース・国際経済・政策",
        "point": "日本の国策や半導体産業（ラピダス）、安全保障の最前線を客観的に伝える通信社です。日本語の重要ニュースを高校生レベルの標準英語に翻訳した記事を読むことで、日本の課題を世界に発信する表現力が身につきます。",
        "tip": "ニュースでよく聞くカタカナ語や政策用語（サプライチェーン、半導体など）が英語でどう表現されるかに注目しましょう。"
    },
    {
        "key": "yahoo",
        "title_en": "Yahoo! News Japan",
        "title_ja": "Yahoo!ニュース（教育・社会特集）",
        "name": "Yahoo! News Japan (Yahoo!ニュース)",
        "badge": "🎒 教育・健康・身近な生活課題",
        "point": "ランドセルの重さやタブレット端末の活用など、中高生自身の生活に密着したホットな話題を扱います。身近な問題だからこそ英語でも共感しやすく、英検の意見論述で自分の考えを述べる材料になります。",
        "tip": "『賛成の理由・反対の理由』を整理しながら読むと、自由英作文のライティング力が劇的にアップします。"
    },
    {
        "key": "getnews",
        "title_en": "GetNews Japan",
        "title_ja": "ガジェット通信（エンタメ・新技術）",
        "name": "GetNews Japan (ガジェット通信)",
        "badge": "🕶️ 最新ガジェット・AI・エンタメ",
        "point": "スマートグラスや最新AIツール、ポップカルチャーのワクワクする進化をいち早くレポートします。『テクノロジーの便利さ』と『使う側のマナー・ルール』の両面を楽しく学べます。",
        "tip": "新しいデジタル機器の説明に出てくる最新のIT英語やカタカナ言葉を、高校基本英語と結びつけて覚えられます。"
    }
]

def build_data_js():
    articles_list = []
    for art in JUNIOR_ARTICLES:
        slug = art["slug"]
        cat = art["category"]
        src_url = art.get("source_url", "").lower()
        media_key = MEDIA_KEY_MAP.get(slug)
        if not media_key:
            if "jiji" in src_url:
                media_key = "jiji"
            elif "yahoo" in src_url:
                media_key = "yahoo"
            elif "getnews" in src_url:
                media_key = "getnews"
            elif "nature" in src_url or "science" in src_url:
                media_key = "nature"
            elif "guardian" in src_url:
                media_key = "the-guardian"
            elif "ft.com" in src_url:
                media_key = "ft"
            elif "reuters" in src_url:
                media_key = "reuters"
            elif "time" in src_url:
                media_key = "time"
            else:
                media_key = "all"
        articles_list.append({
            "slug": slug,
            "category": cat,
            "category_label": art.get("category_label", cat.upper()),
            "date": art.get("date") or DATE_MAP.get(slug, "2026-10-10"),
            "title": art["title"],
            "headline_ja": art["headline_ja"],
            "subhead": art.get("subhead") or art.get("lead_ja", ""),
            "lead_snippet": art.get("lead_snippet") or art.get("lead_ja", "") or art.get("subhead", ""),
            "source_name": art["source_name"],
            "source_media_key": media_key,
            "image": art.get("image") or "https://images.unsplash.com/photo-1504711434969-e33886168f5c?w=1000&auto=format&fit=crop&q=80",
            "path": f"{cat}/{slug}/index.html",
            "senior_path": f"../{cat}/{slug}/index.html"
        })

    js_content = f"""// THE JUNIOR - Master Portal Data & High School Study Knowledge Base
// Contains all 15 Junior articles, daily editions, and Eiken study resources.

const JUNIOR_ARTICLES = {json.dumps(articles_list, ensure_ascii=False, indent=2)};

const JUNIOR_EDITIONS = {json.dumps(EDITIONS_DATA, ensure_ascii=False, indent=2)};

const JUNIOR_STUDY_RESOURCES = {json.dumps(JUNIOR_STUDY_RESOURCES, ensure_ascii=False, indent=2)};
"""

    out_file = os.path.join(JUNIOR_JS_DIR, "junior-data.js")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(js_content)
    print(f"[OK] Generated {out_file} ({len(articles_list)} articles, {len(EDITIONS_DATA)} editions)")

if __name__ == "__main__":
    build_data_js()
