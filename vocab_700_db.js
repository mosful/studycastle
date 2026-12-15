// 台灣國小必背 700+ 英文單字資料庫（對齊教育部 108 課綱與小學英檢 GEPT Kids 核心字彙）
// 由 scripts/build_vocab_700_db.py 自動產出並驗證零重複
const VOCAB_CATEGORIES = {
  "people": {
    "name": "人物家庭與職業",
    "emoji": "👨‍👩‍👧‍👦"
  },
  "body": {
    "name": "身體健康與情緒",
    "emoji": "💪"
  },
  "food": {
    "name": "食物水果與飲料",
    "emoji": "🍽️"
  },
  "animals": {
    "name": "動物與昆蟲",
    "emoji": "🦁"
  },
  "school": {
    "name": "學校文具與科目",
    "emoji": "🏫"
  },
  "home": {
    "name": "居家房間與物品",
    "emoji": "🏠"
  },
  "places": {
    "name": "場所城市與交通",
    "emoji": "🗺️"
  },
  "nature": {
    "name": "自然天氣與季節",
    "emoji": "🌦️"
  },
  "time": {
    "name": "時間星期與數字",
    "emoji": "⏰"
  },
  "clothes": {
    "name": "服飾配件與顏色",
    "emoji": "👕"
  },
  "sports": {
    "name": "運動音樂與休閒",
    "emoji": "⚽"
  },
  "verbs": {
    "name": "核心與進階動詞",
    "emoji": "🏃"
  },
  "adjectives": {
    "name": "常用與進階形容詞",
    "emoji": "✨"
  },
  "grammar": {
    "name": "介系詞副詞與用語",
    "emoji": "🧭"
  }
};

const VOCAB_DB = [
  {
    "word": "family",
    "zh": "家庭；家人",
    "emoji": "👨‍👩‍👧‍👦",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our family."
  },
  {
    "word": "father",
    "zh": "父親；爸爸",
    "emoji": "👨",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our father."
  },
  {
    "word": "mother",
    "zh": "母親；媽媽",
    "emoji": "👩",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our mother."
  },
  {
    "word": "parent",
    "zh": "父母之一",
    "emoji": "👨‍👩‍👧",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our parent."
  },
  {
    "word": "parents",
    "zh": "父母親",
    "emoji": "👨‍👩‍👧",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our parents."
  },
  {
    "word": "brother",
    "zh": "兄弟",
    "emoji": "👦",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our brother."
  },
  {
    "word": "sister",
    "zh": "姊妹",
    "emoji": "👧",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our sister."
  },
  {
    "word": "grandfather",
    "zh": "祖父；外公",
    "emoji": "👴",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our grandfather."
  },
  {
    "word": "grandmother",
    "zh": "祖母；外婆",
    "emoji": "👵",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our grandmother."
  },
  {
    "word": "grandpa",
    "zh": "爺爺；外公",
    "emoji": "👴",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our grandpa."
  },
  {
    "word": "grandma",
    "zh": "奶奶；外婆",
    "emoji": "👵",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our grandma."
  },
  {
    "word": "uncle",
    "zh": "叔叔；舅舅；伯伯",
    "emoji": "🧔",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our uncle."
  },
  {
    "word": "aunt",
    "zh": "阿姨；姑姑；嬸嬸",
    "emoji": "👩",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our aunt."
  },
  {
    "word": "cousin",
    "zh": "堂／表兄弟姊妹",
    "emoji": "🧑",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our cousin."
  },
  {
    "word": "husband",
    "zh": "丈夫",
    "emoji": "🤵",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our husband."
  },
  {
    "word": "wife",
    "zh": "妻子",
    "emoji": "👰",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our wife."
  },
  {
    "word": "son",
    "zh": "兒子",
    "emoji": "👦",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our son."
  },
  {
    "word": "daughter",
    "zh": "女兒",
    "emoji": "👧",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our daughter."
  },
  {
    "word": "baby",
    "zh": "嬰兒",
    "emoji": "👶",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our baby."
  },
  {
    "word": "child",
    "zh": "小孩",
    "emoji": "🧒",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our child."
  },
  {
    "word": "children",
    "zh": "孩子們",
    "emoji": "👧👦",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our children."
  },
  {
    "word": "kid",
    "zh": "小孩",
    "emoji": "🧒",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our kid."
  },
  {
    "word": "boy",
    "zh": "男孩",
    "emoji": "👦",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our boy."
  },
  {
    "word": "girl",
    "zh": "女孩",
    "emoji": "👧",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our girl."
  },
  {
    "word": "man",
    "zh": "男人",
    "emoji": "👨",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our man."
  },
  {
    "word": "woman",
    "zh": "女人",
    "emoji": "👩",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our woman."
  },
  {
    "word": "person",
    "zh": "人",
    "emoji": "🧑",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our person."
  },
  {
    "word": "people",
    "zh": "人們",
    "emoji": "👥",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our people."
  },
  {
    "word": "friend",
    "zh": "朋友",
    "emoji": "🤝",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our friend."
  },
  {
    "word": "classmate",
    "zh": "同班同學",
    "emoji": "🧑‍🎓",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our classmate."
  },
  {
    "word": "neighbor",
    "zh": "鄰居",
    "emoji": "🏘️",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our neighbor."
  },
  {
    "word": "guest",
    "zh": "客人；來賓",
    "emoji": "🙋",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our guest."
  },
  {
    "word": "king",
    "zh": "國王",
    "emoji": "🤴",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our king."
  },
  {
    "word": "queen",
    "zh": "皇后；女王",
    "emoji": "👸",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our queen."
  },
  {
    "word": "prince",
    "zh": "王子",
    "emoji": "🤴",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our prince."
  },
  {
    "word": "princess",
    "zh": "公主",
    "emoji": "👸",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our princess."
  },
  {
    "word": "hero",
    "zh": "英雄",
    "emoji": "🦸",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our hero."
  },
  {
    "word": "teacher",
    "zh": "老師",
    "emoji": "👩‍🏫",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our teacher."
  },
  {
    "word": "student",
    "zh": "學生",
    "emoji": "🧑‍🎓",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our student."
  },
  {
    "word": "doctor",
    "zh": "醫生",
    "emoji": "👨‍⚕️",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our doctor."
  },
  {
    "word": "nurse",
    "zh": "護理師；護士",
    "emoji": "👩‍⚕️",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our nurse."
  },
  {
    "word": "dentist",
    "zh": "牙醫",
    "emoji": "🦷",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our dentist."
  },
  {
    "word": "farmer",
    "zh": "農夫",
    "emoji": "👨‍🌾",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our farmer."
  },
  {
    "word": "cook",
    "zh": "廚師；烹飪",
    "emoji": "👨‍🍳",
    "pos": "n.",
    "cat": "people",
    "level": 1,
    "sample": "Look! That is our cook."
  },
  {
    "word": "baker",
    "zh": "麵包師傅",
    "emoji": "🧑‍🍳",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our baker."
  },
  {
    "word": "driver",
    "zh": "司機",
    "emoji": "🚌",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our driver."
  },
  {
    "word": "pilot",
    "zh": "飛行員；機師",
    "emoji": "👨‍✈️",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our pilot."
  },
  {
    "word": "police",
    "zh": "警察",
    "emoji": "👮",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our police."
  },
  {
    "word": "firefighter",
    "zh": "消防員",
    "emoji": "👨‍🚒",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our firefighter."
  },
  {
    "word": "postman",
    "zh": "郵差",
    "emoji": "📮",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our postman."
  },
  {
    "word": "singer",
    "zh": "歌手",
    "emoji": "🎤",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our singer."
  },
  {
    "word": "dancer",
    "zh": "舞者",
    "emoji": "💃",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our dancer."
  },
  {
    "word": "artist",
    "zh": "藝術家；畫家",
    "emoji": "🎨",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our artist."
  },
  {
    "word": "actor",
    "zh": "男演員",
    "emoji": "🎭",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our actor."
  },
  {
    "word": "actress",
    "zh": "女演員",
    "emoji": "🎭",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our actress."
  },
  {
    "word": "writer",
    "zh": "作家",
    "emoji": "✍️",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our writer."
  },
  {
    "word": "worker",
    "zh": "工人；工作者",
    "emoji": "👷",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our worker."
  },
  {
    "word": "clerk",
    "zh": "店員；辦事員",
    "emoji": "🏪",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our clerk."
  },
  {
    "word": "boss",
    "zh": "老闆",
    "emoji": "💼",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our boss."
  },
  {
    "word": "engineer",
    "zh": "工程師",
    "emoji": "👨‍💻",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our engineer."
  },
  {
    "word": "scientist",
    "zh": "科學家",
    "emoji": "🔬",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our scientist."
  },
  {
    "word": "astronaut",
    "zh": "太空人",
    "emoji": "👨‍🚀",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our astronaut."
  },
  {
    "word": "soldier",
    "zh": "士兵",
    "emoji": "🪖",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our soldier."
  },
  {
    "word": "captain",
    "zh": "船長；隊長",
    "emoji": "⛵",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our captain."
  },
  {
    "word": "coach",
    "zh": "教練",
    "emoji": "📋",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our coach."
  },
  {
    "word": "player",
    "zh": "選手；玩家",
    "emoji": "🏅",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our player."
  },
  {
    "word": "waiter",
    "zh": "男服務生",
    "emoji": "🍽️",
    "pos": "n.",
    "cat": "people",
    "level": 2,
    "sample": "Look! That is our waiter."
  },
  {
    "word": "waitress",
    "zh": "女服務生",
    "emoji": "🍽️",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our waitress."
  },
  {
    "word": "volunteer",
    "zh": "志工",
    "emoji": "🤲",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our volunteer."
  },
  {
    "word": "stranger",
    "zh": "陌生人",
    "emoji": "🕶️",
    "pos": "n.",
    "cat": "people",
    "level": 3,
    "sample": "Look! That is our stranger."
  },
  {
    "word": "body",
    "zh": "身體",
    "emoji": "🧍",
    "pos": "n.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your body every day."
  },
  {
    "word": "head",
    "zh": "頭",
    "emoji": "🗣️",
    "pos": "n.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your head every day."
  },
  {
    "word": "hair",
    "zh": "頭髮",
    "emoji": "💇",
    "pos": "n.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your hair every day."
  },
  {
    "word": "face",
    "zh": "臉",
    "emoji": "🙂",
    "pos": "n.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your face every day."
  },
  {
    "word": "eye",
    "zh": "眼睛",
    "emoji": "👁️",
    "pos": "n.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your eye every day."
  },
  {
    "word": "ear",
    "zh": "耳朵",
    "emoji": "👂",
    "pos": "n.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your ear every day."
  },
  {
    "word": "nose",
    "zh": "鼻子",
    "emoji": "👃",
    "pos": "n.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your nose every day."
  },
  {
    "word": "mouth",
    "zh": "嘴巴",
    "emoji": "👄",
    "pos": "n.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your mouth every day."
  },
  {
    "word": "tooth",
    "zh": "牙齒（單數）",
    "emoji": "🦷",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your tooth every day."
  },
  {
    "word": "teeth",
    "zh": "牙齒（複數）",
    "emoji": "🦷",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your teeth every day."
  },
  {
    "word": "tongue",
    "zh": "舌頭",
    "emoji": "👅",
    "pos": "n.",
    "cat": "body",
    "level": 3,
    "sample": "Take good care of your tongue every day."
  },
  {
    "word": "lip",
    "zh": "嘴唇",
    "emoji": "👄",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your lip every day."
  },
  {
    "word": "neck",
    "zh": "脖子",
    "emoji": "🧣",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your neck every day."
  },
  {
    "word": "shoulder",
    "zh": "肩膀",
    "emoji": "💪",
    "pos": "n.",
    "cat": "body",
    "level": 3,
    "sample": "Take good care of your shoulder every day."
  },
  {
    "word": "arm",
    "zh": "手臂",
    "emoji": "💪",
    "pos": "n.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your arm every day."
  },
  {
    "word": "hand",
    "zh": "手",
    "emoji": "✋",
    "pos": "n.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your hand every day."
  },
  {
    "word": "finger",
    "zh": "手指",
    "emoji": "☝️",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your finger every day."
  },
  {
    "word": "thumb",
    "zh": "大拇指",
    "emoji": "👍",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your thumb every day."
  },
  {
    "word": "chest",
    "zh": "胸部",
    "emoji": "🫁",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your chest every day."
  },
  {
    "word": "back",
    "zh": "背部；後面",
    "emoji": "🧍",
    "pos": "n.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your back every day."
  },
  {
    "word": "stomach",
    "zh": "胃；肚子",
    "emoji": "🤰",
    "pos": "n.",
    "cat": "body",
    "level": 3,
    "sample": "Take good care of your stomach every day."
  },
  {
    "word": "leg",
    "zh": "腿",
    "emoji": "🦵",
    "pos": "n.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your leg every day."
  },
  {
    "word": "knee",
    "zh": "膝蓋",
    "emoji": "🦵",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your knee every day."
  },
  {
    "word": "foot",
    "zh": "腳（單數）",
    "emoji": "🦶",
    "pos": "n.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your foot every day."
  },
  {
    "word": "feet",
    "zh": "腳（複數）",
    "emoji": "🦶",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your feet every day."
  },
  {
    "word": "toe",
    "zh": "腳趾",
    "emoji": "🦶",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your toe every day."
  },
  {
    "word": "heart",
    "zh": "心臟；愛心",
    "emoji": "❤️",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your heart every day."
  },
  {
    "word": "brain",
    "zh": "大腦",
    "emoji": "🧠",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your brain every day."
  },
  {
    "word": "bone",
    "zh": "骨頭",
    "emoji": "🦴",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your bone every day."
  },
  {
    "word": "skin",
    "zh": "皮膚",
    "emoji": "🧴",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your skin every day."
  },
  {
    "word": "blood",
    "zh": "血液",
    "emoji": "🩸",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your blood every day."
  },
  {
    "word": "voice",
    "zh": "聲音；嗓音",
    "emoji": "🗣️",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your voice every day."
  },
  {
    "word": "smile",
    "zh": "微笑",
    "emoji": "😊",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your smile every day."
  },
  {
    "word": "tear",
    "zh": "眼淚",
    "emoji": "😢",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your tear every day."
  },
  {
    "word": "health",
    "zh": "健康",
    "emoji": "💚",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your health every day."
  },
  {
    "word": "healthy",
    "zh": "健康的",
    "emoji": "🥗",
    "pos": "adj.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your healthy every day."
  },
  {
    "word": "sick",
    "zh": "生病的",
    "emoji": "🤒",
    "pos": "adj.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your sick every day."
  },
  {
    "word": "ill",
    "zh": "生病的",
    "emoji": "🤒",
    "pos": "adj.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your ill every day."
  },
  {
    "word": "fever",
    "zh": "發燒",
    "emoji": "🌡️",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your fever every day."
  },
  {
    "word": "cough",
    "zh": "咳嗽",
    "emoji": "😷",
    "pos": "n.",
    "cat": "body",
    "level": 3,
    "sample": "Take good care of your cough every day."
  },
  {
    "word": "headache",
    "zh": "頭痛",
    "emoji": "🤕",
    "pos": "n.",
    "cat": "body",
    "level": 3,
    "sample": "Take good care of your headache every day."
  },
  {
    "word": "stomachache",
    "zh": "胃痛；肚子痛",
    "emoji": "🤢",
    "pos": "n.",
    "cat": "body",
    "level": 3,
    "sample": "Take good care of your stomachache every day."
  },
  {
    "word": "toothache",
    "zh": "牙痛",
    "emoji": "🦷",
    "pos": "n.",
    "cat": "body",
    "level": 3,
    "sample": "Take good care of your toothache every day."
  },
  {
    "word": "medicine",
    "zh": "藥物",
    "emoji": "💊",
    "pos": "n.",
    "cat": "body",
    "level": 3,
    "sample": "Take good care of your medicine every day."
  },
  {
    "word": "pain",
    "zh": "疼痛",
    "emoji": "😣",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your pain every day."
  },
  {
    "word": "hurt",
    "zh": "受傷；疼痛",
    "emoji": "🩹",
    "pos": "v.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your hurt every day."
  },
  {
    "word": "rest",
    "zh": "休息",
    "emoji": "🛋️",
    "pos": "n.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your rest every day."
  },
  {
    "word": "tired",
    "zh": "疲倦的",
    "emoji": "😪",
    "pos": "adj.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your tired every day."
  },
  {
    "word": "sleepy",
    "zh": "想睡的",
    "emoji": "😴",
    "pos": "adj.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your sleepy every day."
  },
  {
    "word": "hungry",
    "zh": "飢餓的",
    "emoji": "🍽️",
    "pos": "adj.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your hungry every day."
  },
  {
    "word": "thirsty",
    "zh": "口渴的",
    "emoji": "🥤",
    "pos": "adj.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your thirsty every day."
  },
  {
    "word": "full",
    "zh": "飽的；滿的",
    "emoji": "😋",
    "pos": "adj.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your full every day."
  },
  {
    "word": "happy",
    "zh": "快樂的",
    "emoji": "😄",
    "pos": "adj.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your happy every day."
  },
  {
    "word": "sad",
    "zh": "難過的",
    "emoji": "😢",
    "pos": "adj.",
    "cat": "body",
    "level": 1,
    "sample": "Take good care of your sad every day."
  },
  {
    "word": "angry",
    "zh": "生氣的",
    "emoji": "😠",
    "pos": "adj.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your angry every day."
  },
  {
    "word": "afraid",
    "zh": "害怕的",
    "emoji": "😨",
    "pos": "adj.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your afraid every day."
  },
  {
    "word": "scared",
    "zh": "驚恐的；害怕的",
    "emoji": "😱",
    "pos": "adj.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your scared every day."
  },
  {
    "word": "excited",
    "zh": "興奮的",
    "emoji": "🤩",
    "pos": "adj.",
    "cat": "body",
    "level": 3,
    "sample": "Take good care of your excited every day."
  },
  {
    "word": "nervous",
    "zh": "緊張的",
    "emoji": "😰",
    "pos": "adj.",
    "cat": "body",
    "level": 3,
    "sample": "Take good care of your nervous every day."
  },
  {
    "word": "worried",
    "zh": "擔心的",
    "emoji": "😟",
    "pos": "adj.",
    "cat": "body",
    "level": 3,
    "sample": "Take good care of your worried every day."
  },
  {
    "word": "surprised",
    "zh": "驚訝的",
    "emoji": "😲",
    "pos": "adj.",
    "cat": "body",
    "level": 3,
    "sample": "Take good care of your surprised every day."
  },
  {
    "word": "bored",
    "zh": "無聊的",
    "emoji": "🥱",
    "pos": "adj.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your bored every day."
  },
  {
    "word": "proud",
    "zh": "驕傲的；自豪的",
    "emoji": "😌",
    "pos": "adj.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your proud every day."
  },
  {
    "word": "lonely",
    "zh": "孤單的",
    "emoji": "😔",
    "pos": "adj.",
    "cat": "body",
    "level": 2,
    "sample": "Take good care of your lonely every day."
  },
  {
    "word": "food",
    "zh": "食物",
    "emoji": "🍱",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh food?"
  },
  {
    "word": "meal",
    "zh": "一餐",
    "emoji": "🍽️",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh meal?"
  },
  {
    "word": "breakfast",
    "zh": "早餐",
    "emoji": "🥞",
    "pos": "n.",
    "cat": "food",
    "level": 3,
    "sample": "Would you like some fresh breakfast?"
  },
  {
    "word": "lunch",
    "zh": "午餐",
    "emoji": "🍱",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh lunch?"
  },
  {
    "word": "dinner",
    "zh": "晚餐",
    "emoji": "🍲",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh dinner?"
  },
  {
    "word": "snack",
    "zh": "點心；零食",
    "emoji": "🍿",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh snack?"
  },
  {
    "word": "dessert",
    "zh": "甜點",
    "emoji": "🍮",
    "pos": "n.",
    "cat": "food",
    "level": 3,
    "sample": "Would you like some fresh dessert?"
  },
  {
    "word": "apple",
    "zh": "蘋果",
    "emoji": "🍎",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh apple?"
  },
  {
    "word": "banana",
    "zh": "香蕉",
    "emoji": "🍌",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh banana?"
  },
  {
    "word": "orange",
    "zh": "柳橙；橘子",
    "emoji": "🍊",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh orange?"
  },
  {
    "word": "grape",
    "zh": "葡萄",
    "emoji": "🍇",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh grape?"
  },
  {
    "word": "peach",
    "zh": "桃子",
    "emoji": "🍑",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh peach?"
  },
  {
    "word": "pear",
    "zh": "梨子",
    "emoji": "🍐",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh pear?"
  },
  {
    "word": "lemon",
    "zh": "檸檬",
    "emoji": "🍋",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh lemon?"
  },
  {
    "word": "mango",
    "zh": "芒果",
    "emoji": "🥭",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh mango?"
  },
  {
    "word": "melon",
    "zh": "甜瓜；哈密瓜",
    "emoji": "🍈",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh melon?"
  },
  {
    "word": "watermelon",
    "zh": "西瓜",
    "emoji": "🍉",
    "pos": "n.",
    "cat": "food",
    "level": 3,
    "sample": "Would you like some fresh watermelon?"
  },
  {
    "word": "strawberry",
    "zh": "草莓",
    "emoji": "🍓",
    "pos": "n.",
    "cat": "food",
    "level": 3,
    "sample": "Would you like some fresh strawberry?"
  },
  {
    "word": "pineapple",
    "zh": "鳳梨",
    "emoji": "🍍",
    "pos": "n.",
    "cat": "food",
    "level": 3,
    "sample": "Would you like some fresh pineapple?"
  },
  {
    "word": "cherry",
    "zh": "櫻桃",
    "emoji": "🍒",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh cherry?"
  },
  {
    "word": "papaya",
    "zh": "木瓜",
    "emoji": "🥭",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh papaya?"
  },
  {
    "word": "guava",
    "zh": "芭樂",
    "emoji": "🍐",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh guava?"
  },
  {
    "word": "fruit",
    "zh": "水果",
    "emoji": "🍓",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh fruit?"
  },
  {
    "word": "vegetable",
    "zh": "蔬菜",
    "emoji": "🥦",
    "pos": "n.",
    "cat": "food",
    "level": 3,
    "sample": "Would you like some fresh vegetable?"
  },
  {
    "word": "tomato",
    "zh": "番茄",
    "emoji": "🍅",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh tomato?"
  },
  {
    "word": "potato",
    "zh": "馬鈴薯",
    "emoji": "🥔",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh potato?"
  },
  {
    "word": "carrot",
    "zh": "胡蘿蔔",
    "emoji": "🥕",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh carrot?"
  },
  {
    "word": "corn",
    "zh": "玉米",
    "emoji": "🌽",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh corn?"
  },
  {
    "word": "onion",
    "zh": "洋蔥",
    "emoji": "🧅",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh onion?"
  },
  {
    "word": "cabbage",
    "zh": "高麗菜",
    "emoji": "🥬",
    "pos": "n.",
    "cat": "food",
    "level": 3,
    "sample": "Would you like some fresh cabbage?"
  },
  {
    "word": "cucumber",
    "zh": "小黃瓜",
    "emoji": "🥒",
    "pos": "n.",
    "cat": "food",
    "level": 3,
    "sample": "Would you like some fresh cucumber?"
  },
  {
    "word": "pumpkin",
    "zh": "南瓜",
    "emoji": "🎃",
    "pos": "n.",
    "cat": "food",
    "level": 3,
    "sample": "Would you like some fresh pumpkin?"
  },
  {
    "word": "bean",
    "zh": "豆子",
    "emoji": "🫘",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh bean?"
  },
  {
    "word": "rice",
    "zh": "米飯",
    "emoji": "🍚",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh rice?"
  },
  {
    "word": "noodle",
    "zh": "麵條",
    "emoji": "🍜",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh noodle?"
  },
  {
    "word": "bread",
    "zh": "麵包",
    "emoji": "🍞",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh bread?"
  },
  {
    "word": "toast",
    "zh": "吐司",
    "emoji": "🍞",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh toast?"
  },
  {
    "word": "sandwich",
    "zh": "三明治",
    "emoji": "🥪",
    "pos": "n.",
    "cat": "food",
    "level": 3,
    "sample": "Would you like some fresh sandwich?"
  },
  {
    "word": "hamburger",
    "zh": "漢堡",
    "emoji": "🍔",
    "pos": "n.",
    "cat": "food",
    "level": 3,
    "sample": "Would you like some fresh hamburger?"
  },
  {
    "word": "pizza",
    "zh": "披薩",
    "emoji": "🍕",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh pizza?"
  },
  {
    "word": "hot dog",
    "zh": "熱狗",
    "emoji": "🌭",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh hot dog?"
  },
  {
    "word": "dumpling",
    "zh": "水餃",
    "emoji": "🥟",
    "pos": "n.",
    "cat": "food",
    "level": 3,
    "sample": "Would you like some fresh dumpling?"
  },
  {
    "word": "soup",
    "zh": "湯",
    "emoji": "🍲",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh soup?"
  },
  {
    "word": "salad",
    "zh": "沙拉",
    "emoji": "🥗",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh salad?"
  },
  {
    "word": "egg",
    "zh": "蛋",
    "emoji": "🥚",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh egg?"
  },
  {
    "word": "meat",
    "zh": "肉",
    "emoji": "🥩",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh meat?"
  },
  {
    "word": "beef",
    "zh": "牛肉",
    "emoji": "🥩",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh beef?"
  },
  {
    "word": "pork",
    "zh": "豬肉",
    "emoji": "🥓",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh pork?"
  },
  {
    "word": "chicken",
    "zh": "雞肉；雞",
    "emoji": "🍗",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh chicken?"
  },
  {
    "word": "steak",
    "zh": "牛排",
    "emoji": "🥩",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh steak?"
  },
  {
    "word": "sausage",
    "zh": "香腸",
    "emoji": "🌭",
    "pos": "n.",
    "cat": "food",
    "level": 3,
    "sample": "Would you like some fresh sausage?"
  },
  {
    "word": "cheese",
    "zh": "起司；乳酪",
    "emoji": "🧀",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh cheese?"
  },
  {
    "word": "butter",
    "zh": "奶油",
    "emoji": "🧈",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh butter?"
  },
  {
    "word": "cake",
    "zh": "蛋糕",
    "emoji": "🎂",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh cake?"
  },
  {
    "word": "cookie",
    "zh": "餅乾",
    "emoji": "🍪",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh cookie?"
  },
  {
    "word": "candy",
    "zh": "糖果",
    "emoji": "🍬",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh candy?"
  },
  {
    "word": "chocolate",
    "zh": "巧克力",
    "emoji": "🍫",
    "pos": "n.",
    "cat": "food",
    "level": 3,
    "sample": "Would you like some fresh chocolate?"
  },
  {
    "word": "ice cream",
    "zh": "冰淇淋",
    "emoji": "🍦",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh ice cream?"
  },
  {
    "word": "pie",
    "zh": "派；餡餅",
    "emoji": "🥧",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh pie?"
  },
  {
    "word": "popcorn",
    "zh": "爆米花",
    "emoji": "🍿",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh popcorn?"
  },
  {
    "word": "honey",
    "zh": "蜂蜜",
    "emoji": "🍯",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh honey?"
  },
  {
    "word": "sugar",
    "zh": "糖",
    "emoji": "🧂",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh sugar?"
  },
  {
    "word": "salt",
    "zh": "鹽",
    "emoji": "🧂",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh salt?"
  },
  {
    "word": "pepper",
    "zh": "胡椒",
    "emoji": "🌶️",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh pepper?"
  },
  {
    "word": "water",
    "zh": "水",
    "emoji": "💧",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh water?"
  },
  {
    "word": "milk",
    "zh": "牛奶",
    "emoji": "🥛",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh milk?"
  },
  {
    "word": "juice",
    "zh": "果汁",
    "emoji": "🧃",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh juice?"
  },
  {
    "word": "tea",
    "zh": "茶",
    "emoji": "🍵",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh tea?"
  },
  {
    "word": "coffee",
    "zh": "咖啡",
    "emoji": "☕",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh coffee?"
  },
  {
    "word": "soda",
    "zh": "汽水",
    "emoji": "🥤",
    "pos": "n.",
    "cat": "food",
    "level": 2,
    "sample": "Would you like some fresh soda?"
  },
  {
    "word": "cola",
    "zh": "可樂",
    "emoji": "🥤",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh cola?"
  },
  {
    "word": "drink",
    "zh": "飲料；喝",
    "emoji": "🥤",
    "pos": "n.",
    "cat": "food",
    "level": 1,
    "sample": "Would you like some fresh drink?"
  },
  {
    "word": "animal",
    "zh": "動物",
    "emoji": "🐾",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute animal at the nature park."
  },
  {
    "word": "pet",
    "zh": "寵物",
    "emoji": "🐾",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute pet at the nature park."
  },
  {
    "word": "dog",
    "zh": "狗",
    "emoji": "🐶",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute dog at the nature park."
  },
  {
    "word": "puppy",
    "zh": "小狗",
    "emoji": "🐶",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute puppy at the nature park."
  },
  {
    "word": "cat",
    "zh": "貓",
    "emoji": "🐱",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute cat at the nature park."
  },
  {
    "word": "kitten",
    "zh": "小貓",
    "emoji": "🐱",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute kitten at the nature park."
  },
  {
    "word": "bird",
    "zh": "鳥",
    "emoji": "🐦",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute bird at the nature park."
  },
  {
    "word": "fish",
    "zh": "魚",
    "emoji": "🐟",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute fish at the nature park."
  },
  {
    "word": "rabbit",
    "zh": "兔子",
    "emoji": "🐰",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute rabbit at the nature park."
  },
  {
    "word": "mouse",
    "zh": "老鼠",
    "emoji": "🐭",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute mouse at the nature park."
  },
  {
    "word": "hamster",
    "zh": "倉鼠",
    "emoji": "🐹",
    "pos": "n.",
    "cat": "animals",
    "level": 3,
    "sample": "We saw a cute hamster at the nature park."
  },
  {
    "word": "turtle",
    "zh": "烏龜",
    "emoji": "🐢",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute turtle at the nature park."
  },
  {
    "word": "frog",
    "zh": "青蛙",
    "emoji": "🐸",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute frog at the nature park."
  },
  {
    "word": "duck",
    "zh": "鴨子",
    "emoji": "🦆",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute duck at the nature park."
  },
  {
    "word": "goose",
    "zh": "鵝",
    "emoji": "🪿",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute goose at the nature park."
  },
  {
    "word": "pig",
    "zh": "豬",
    "emoji": "🐷",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute pig at the nature park."
  },
  {
    "word": "cow",
    "zh": "母牛；乳牛",
    "emoji": "🐄",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute cow at the nature park."
  },
  {
    "word": "horse",
    "zh": "馬",
    "emoji": "🐴",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute horse at the nature park."
  },
  {
    "word": "sheep",
    "zh": "綿羊",
    "emoji": "🐑",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute sheep at the nature park."
  },
  {
    "word": "goat",
    "zh": "山羊",
    "emoji": "🐐",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute goat at the nature park."
  },
  {
    "word": "donkey",
    "zh": "驢子",
    "emoji": "🫏",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute donkey at the nature park."
  },
  {
    "word": "lion",
    "zh": "獅子",
    "emoji": "🦁",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute lion at the nature park."
  },
  {
    "word": "tiger",
    "zh": "老虎",
    "emoji": "🐯",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute tiger at the nature park."
  },
  {
    "word": "bear",
    "zh": "熊",
    "emoji": "🐻",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute bear at the nature park."
  },
  {
    "word": "panda",
    "zh": "熊貓",
    "emoji": "🐼",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute panda at the nature park."
  },
  {
    "word": "koala",
    "zh": "無尾熊",
    "emoji": "🐨",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute koala at the nature park."
  },
  {
    "word": "kangaroo",
    "zh": "袋鼠",
    "emoji": "🦘",
    "pos": "n.",
    "cat": "animals",
    "level": 3,
    "sample": "We saw a cute kangaroo at the nature park."
  },
  {
    "word": "elephant",
    "zh": "大象",
    "emoji": "🐘",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute elephant at the nature park."
  },
  {
    "word": "giraffe",
    "zh": "長頸鹿",
    "emoji": "🦒",
    "pos": "n.",
    "cat": "animals",
    "level": 3,
    "sample": "We saw a cute giraffe at the nature park."
  },
  {
    "word": "zebra",
    "zh": "斑馬",
    "emoji": "🦓",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute zebra at the nature park."
  },
  {
    "word": "monkey",
    "zh": "猴子",
    "emoji": "🐵",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute monkey at the nature park."
  },
  {
    "word": "gorilla",
    "zh": "大猩猩",
    "emoji": "🦍",
    "pos": "n.",
    "cat": "animals",
    "level": 3,
    "sample": "We saw a cute gorilla at the nature park."
  },
  {
    "word": "hippo",
    "zh": "河馬",
    "emoji": "🦛",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute hippo at the nature park."
  },
  {
    "word": "wolf",
    "zh": "狼",
    "emoji": "🐺",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute wolf at the nature park."
  },
  {
    "word": "fox",
    "zh": "狐狸",
    "emoji": "🦊",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute fox at the nature park."
  },
  {
    "word": "deer",
    "zh": "鹿",
    "emoji": "🦌",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute deer at the nature park."
  },
  {
    "word": "camel",
    "zh": "駱駝",
    "emoji": "🐪",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute camel at the nature park."
  },
  {
    "word": "squirrel",
    "zh": "松鼠",
    "emoji": "🐿️",
    "pos": "n.",
    "cat": "animals",
    "level": 3,
    "sample": "We saw a cute squirrel at the nature park."
  },
  {
    "word": "bat",
    "zh": "蝙蝠",
    "emoji": "🦇",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute bat at the nature park."
  },
  {
    "word": "owl",
    "zh": "貓頭鷹",
    "emoji": "🦉",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute owl at the nature park."
  },
  {
    "word": "eagle",
    "zh": "老鷹",
    "emoji": "🦅",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute eagle at the nature park."
  },
  {
    "word": "penguin",
    "zh": "企鵝",
    "emoji": "🐧",
    "pos": "n.",
    "cat": "animals",
    "level": 3,
    "sample": "We saw a cute penguin at the nature park."
  },
  {
    "word": "parrot",
    "zh": "鸚鵡",
    "emoji": "🦜",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute parrot at the nature park."
  },
  {
    "word": "swan",
    "zh": "天鵝",
    "emoji": "🦢",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute swan at the nature park."
  },
  {
    "word": "snake",
    "zh": "蛇",
    "emoji": "🐍",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute snake at the nature park."
  },
  {
    "word": "lizard",
    "zh": "蜥蜴",
    "emoji": "🦎",
    "pos": "n.",
    "cat": "animals",
    "level": 3,
    "sample": "We saw a cute lizard at the nature park."
  },
  {
    "word": "crocodile",
    "zh": "鱷魚",
    "emoji": "🐊",
    "pos": "n.",
    "cat": "animals",
    "level": 3,
    "sample": "We saw a cute crocodile at the nature park."
  },
  {
    "word": "dinosaur",
    "zh": "恐龍",
    "emoji": "🦕",
    "pos": "n.",
    "cat": "animals",
    "level": 3,
    "sample": "We saw a cute dinosaur at the nature park."
  },
  {
    "word": "whale",
    "zh": "鯨魚",
    "emoji": "🐋",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute whale at the nature park."
  },
  {
    "word": "dolphin",
    "zh": "海豚",
    "emoji": "🐬",
    "pos": "n.",
    "cat": "animals",
    "level": 3,
    "sample": "We saw a cute dolphin at the nature park."
  },
  {
    "word": "shark",
    "zh": "鯊魚",
    "emoji": "🦈",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute shark at the nature park."
  },
  {
    "word": "octopus",
    "zh": "章魚",
    "emoji": "🐙",
    "pos": "n.",
    "cat": "animals",
    "level": 3,
    "sample": "We saw a cute octopus at the nature park."
  },
  {
    "word": "crab",
    "zh": "螃蟹",
    "emoji": "🦀",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute crab at the nature park."
  },
  {
    "word": "shrimp",
    "zh": "蝦子",
    "emoji": "🦐",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute shrimp at the nature park."
  },
  {
    "word": "insect",
    "zh": "昆蟲",
    "emoji": "🐞",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute insect at the nature park."
  },
  {
    "word": "ant",
    "zh": "螞蟻",
    "emoji": "🐜",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute ant at the nature park."
  },
  {
    "word": "bee",
    "zh": "蜜蜂",
    "emoji": "🐝",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute bee at the nature park."
  },
  {
    "word": "butterfly",
    "zh": "蝴蝶",
    "emoji": "🦋",
    "pos": "n.",
    "cat": "animals",
    "level": 3,
    "sample": "We saw a cute butterfly at the nature park."
  },
  {
    "word": "dragonfly",
    "zh": "蜻蜓",
    "emoji": "🪰",
    "pos": "n.",
    "cat": "animals",
    "level": 3,
    "sample": "We saw a cute dragonfly at the nature park."
  },
  {
    "word": "spider",
    "zh": "蜘蛛",
    "emoji": "🕷️",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute spider at the nature park."
  },
  {
    "word": "mosquito",
    "zh": "蚊子",
    "emoji": "🦟",
    "pos": "n.",
    "cat": "animals",
    "level": 3,
    "sample": "We saw a cute mosquito at the nature park."
  },
  {
    "word": "bug",
    "zh": "蟲子",
    "emoji": "🐛",
    "pos": "n.",
    "cat": "animals",
    "level": 1,
    "sample": "We saw a cute bug at the nature park."
  },
  {
    "word": "tail",
    "zh": "尾巴",
    "emoji": "🐾",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute tail at the nature park."
  },
  {
    "word": "wing",
    "zh": "翅膀",
    "emoji": "🪽",
    "pos": "n.",
    "cat": "animals",
    "level": 2,
    "sample": "We saw a cute wing at the nature park."
  },
  {
    "word": "school",
    "zh": "學校",
    "emoji": "🏫",
    "pos": "n.",
    "cat": "school",
    "level": 1,
    "sample": "Don't forget your school for class today."
  },
  {
    "word": "class",
    "zh": "班級；課堂",
    "emoji": "🧑‍🏫",
    "pos": "n.",
    "cat": "school",
    "level": 1,
    "sample": "Don't forget your class for class today."
  },
  {
    "word": "classroom",
    "zh": "教室",
    "emoji": "🏫",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your classroom for class today."
  },
  {
    "word": "grade",
    "zh": "年級；成績",
    "emoji": "📊",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your grade for class today."
  },
  {
    "word": "lesson",
    "zh": "課程；一堂課",
    "emoji": "📖",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your lesson for class today."
  },
  {
    "word": "subject",
    "zh": "科目；主題",
    "emoji": "📚",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your subject for class today."
  },
  {
    "word": "English",
    "zh": "英語",
    "emoji": "🔤",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your English for class today."
  },
  {
    "word": "Chinese",
    "zh": "國語；中文",
    "emoji": "🀄",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your Chinese for class today."
  },
  {
    "word": "math",
    "zh": "數學",
    "emoji": "➗",
    "pos": "n.",
    "cat": "school",
    "level": 1,
    "sample": "Don't forget your math for class today."
  },
  {
    "word": "science",
    "zh": "自然科學",
    "emoji": "🔬",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your science for class today."
  },
  {
    "word": "music",
    "zh": "音樂",
    "emoji": "🎵",
    "pos": "n.",
    "cat": "school",
    "level": 1,
    "sample": "Don't forget your music for class today."
  },
  {
    "word": "art",
    "zh": "美術；藝術",
    "emoji": "🎨",
    "pos": "n.",
    "cat": "school",
    "level": 1,
    "sample": "Don't forget your art for class today."
  },
  {
    "word": "history",
    "zh": "歷史",
    "emoji": "🏛️",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your history for class today."
  },
  {
    "word": "geography",
    "zh": "地理",
    "emoji": "🌍",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your geography for class today."
  },
  {
    "word": "homework",
    "zh": "家庭作業",
    "emoji": "📝",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your homework for class today."
  },
  {
    "word": "test",
    "zh": "測驗；考試",
    "emoji": "📝",
    "pos": "n.",
    "cat": "school",
    "level": 1,
    "sample": "Don't forget your test for class today."
  },
  {
    "word": "exam",
    "zh": "大考；考試",
    "emoji": "📄",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your exam for class today."
  },
  {
    "word": "quiz",
    "zh": "隨堂小考",
    "emoji": "❓",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your quiz for class today."
  },
  {
    "word": "question",
    "zh": "問題",
    "emoji": "❓",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your question for class today."
  },
  {
    "word": "answer",
    "zh": "答案；回答",
    "emoji": "💡",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your answer for class today."
  },
  {
    "word": "example",
    "zh": "例子；範例",
    "emoji": "📌",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your example for class today."
  },
  {
    "word": "mistake",
    "zh": "錯誤",
    "emoji": "❌",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your mistake for class today."
  },
  {
    "word": "score",
    "zh": "分數",
    "emoji": "💯",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your score for class today."
  },
  {
    "word": "prize",
    "zh": "獎品；獎項",
    "emoji": "🏆",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your prize for class today."
  },
  {
    "word": "book",
    "zh": "書本",
    "emoji": "📘",
    "pos": "n.",
    "cat": "school",
    "level": 1,
    "sample": "Don't forget your book for class today."
  },
  {
    "word": "notebook",
    "zh": "筆記本",
    "emoji": "📓",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your notebook for class today."
  },
  {
    "word": "workbook",
    "zh": "習作簿",
    "emoji": "📒",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your workbook for class today."
  },
  {
    "word": "textbook",
    "zh": "課本",
    "emoji": "📕",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your textbook for class today."
  },
  {
    "word": "dictionary",
    "zh": "字典",
    "emoji": "📖",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your dictionary for class today."
  },
  {
    "word": "story",
    "zh": "故事",
    "emoji": "📚",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your story for class today."
  },
  {
    "word": "page",
    "zh": "頁",
    "emoji": "📄",
    "pos": "n.",
    "cat": "school",
    "level": 1,
    "sample": "Don't forget your page for class today."
  },
  {
    "word": "word",
    "zh": "單字；詞",
    "emoji": "🔤",
    "pos": "n.",
    "cat": "school",
    "level": 1,
    "sample": "Don't forget your word for class today."
  },
  {
    "word": "letter",
    "zh": "字母；信件",
    "emoji": "✉️",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your letter for class today."
  },
  {
    "word": "sentence",
    "zh": "句子",
    "emoji": "💬",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your sentence for class today."
  },
  {
    "word": "pen",
    "zh": "原子筆",
    "emoji": "🖊️",
    "pos": "n.",
    "cat": "school",
    "level": 1,
    "sample": "Don't forget your pen for class today."
  },
  {
    "word": "pencil",
    "zh": "鉛筆",
    "emoji": "✏️",
    "pos": "n.",
    "cat": "school",
    "level": 1,
    "sample": "Don't forget your pencil for class today."
  },
  {
    "word": "marker",
    "zh": "彩色筆；麥克筆",
    "emoji": "🖍️",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your marker for class today."
  },
  {
    "word": "crayon",
    "zh": "蠟筆",
    "emoji": "🖍️",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your crayon for class today."
  },
  {
    "word": "eraser",
    "zh": "橡皮擦",
    "emoji": "🧽",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your eraser for class today."
  },
  {
    "word": "ruler",
    "zh": "尺",
    "emoji": "📏",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your ruler for class today."
  },
  {
    "word": "scissors",
    "zh": "剪刀",
    "emoji": "✂️",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your scissors for class today."
  },
  {
    "word": "glue",
    "zh": "膠水",
    "emoji": "🧴",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your glue for class today."
  },
  {
    "word": "tape",
    "zh": "膠帶",
    "emoji": "🩹",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your tape for class today."
  },
  {
    "word": "paper",
    "zh": "紙張",
    "emoji": "📄",
    "pos": "n.",
    "cat": "school",
    "level": 1,
    "sample": "Don't forget your paper for class today."
  },
  {
    "word": "chalk",
    "zh": "粉筆",
    "emoji": "🖍️",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your chalk for class today."
  },
  {
    "word": "blackboard",
    "zh": "黑板",
    "emoji": "🧑‍🏫",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your blackboard for class today."
  },
  {
    "word": "desk",
    "zh": "書桌",
    "emoji": "🪑",
    "pos": "n.",
    "cat": "school",
    "level": 1,
    "sample": "Don't forget your desk for class today."
  },
  {
    "word": "chair",
    "zh": "椅子",
    "emoji": "🪑",
    "pos": "n.",
    "cat": "school",
    "level": 1,
    "sample": "Don't forget your chair for class today."
  },
  {
    "word": "backpack",
    "zh": "後背包；書包",
    "emoji": "🎒",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your backpack for class today."
  },
  {
    "word": "schoolbag",
    "zh": "書包",
    "emoji": "🎒",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your schoolbag for class today."
  },
  {
    "word": "uniform",
    "zh": "制服",
    "emoji": "👔",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your uniform for class today."
  },
  {
    "word": "library",
    "zh": "圖書館",
    "emoji": "📚",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your library for class today."
  },
  {
    "word": "playground",
    "zh": "操場；遊樂場",
    "emoji": "🛝",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your playground for class today."
  },
  {
    "word": "gym",
    "zh": "體育館",
    "emoji": "🏀",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your gym for class today."
  },
  {
    "word": "office",
    "zh": "辦公室",
    "emoji": "🏢",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your office for class today."
  },
  {
    "word": "club",
    "zh": "社團",
    "emoji": "🎭",
    "pos": "n.",
    "cat": "school",
    "level": 2,
    "sample": "Don't forget your club for class today."
  },
  {
    "word": "schedule",
    "zh": "課表；行程表",
    "emoji": "📅",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your schedule for class today."
  },
  {
    "word": "knowledge",
    "zh": "知識",
    "emoji": "🧠",
    "pos": "n.",
    "cat": "school",
    "level": 3,
    "sample": "Don't forget your knowledge for class today."
  },
  {
    "word": "home",
    "zh": "家",
    "emoji": "🏡",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the home neat and tidy."
  },
  {
    "word": "house",
    "zh": "房子",
    "emoji": "🏠",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the house neat and tidy."
  },
  {
    "word": "apartment",
    "zh": "公寓",
    "emoji": "🏢",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the apartment neat and tidy."
  },
  {
    "word": "room",
    "zh": "房間",
    "emoji": "🚪",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the room neat and tidy."
  },
  {
    "word": "bedroom",
    "zh": "臥室",
    "emoji": "🛏️",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the bedroom neat and tidy."
  },
  {
    "word": "bathroom",
    "zh": "浴室；洗手間",
    "emoji": "🛁",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the bathroom neat and tidy."
  },
  {
    "word": "kitchen",
    "zh": "廚房",
    "emoji": "🍳",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the kitchen neat and tidy."
  },
  {
    "word": "living room",
    "zh": "客廳",
    "emoji": "🛋️",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the living room neat and tidy."
  },
  {
    "word": "dining room",
    "zh": "餐廳（家用）",
    "emoji": "🍽️",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the dining room neat and tidy."
  },
  {
    "word": "balcony",
    "zh": "陽台",
    "emoji": "🪴",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the balcony neat and tidy."
  },
  {
    "word": "garage",
    "zh": "車庫",
    "emoji": "🚗",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the garage neat and tidy."
  },
  {
    "word": "garden",
    "zh": "花園",
    "emoji": "🌷",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the garden neat and tidy."
  },
  {
    "word": "yard",
    "zh": "庭院",
    "emoji": "🌳",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the yard neat and tidy."
  },
  {
    "word": "door",
    "zh": "門",
    "emoji": "🚪",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the door neat and tidy."
  },
  {
    "word": "window",
    "zh": "窗戶",
    "emoji": "🪟",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the window neat and tidy."
  },
  {
    "word": "wall",
    "zh": "牆壁",
    "emoji": "🧱",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the wall neat and tidy."
  },
  {
    "word": "floor",
    "zh": "地板；樓層",
    "emoji": "🪜",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the floor neat and tidy."
  },
  {
    "word": "roof",
    "zh": "屋頂",
    "emoji": "🏠",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the roof neat and tidy."
  },
  {
    "word": "stairs",
    "zh": "樓梯",
    "emoji": "🪜",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the stairs neat and tidy."
  },
  {
    "word": "bed",
    "zh": "床",
    "emoji": "🛏️",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the bed neat and tidy."
  },
  {
    "word": "pillow",
    "zh": "枕頭",
    "emoji": "🛏️",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the pillow neat and tidy."
  },
  {
    "word": "blanket",
    "zh": "毛毯；被子",
    "emoji": "🛏️",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the blanket neat and tidy."
  },
  {
    "word": "sofa",
    "zh": "沙發",
    "emoji": "🛋️",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the sofa neat and tidy."
  },
  {
    "word": "table",
    "zh": "桌子",
    "emoji": "🪑",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the table neat and tidy."
  },
  {
    "word": "lamp",
    "zh": "檯燈",
    "emoji": "💡",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the lamp neat and tidy."
  },
  {
    "word": "light",
    "zh": "燈光；輕的",
    "emoji": "💡",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the light neat and tidy."
  },
  {
    "word": "fan",
    "zh": "電風扇",
    "emoji": "🌀",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the fan neat and tidy."
  },
  {
    "word": "clock",
    "zh": "時鐘",
    "emoji": "🕐",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the clock neat and tidy."
  },
  {
    "word": "mirror",
    "zh": "鏡子",
    "emoji": "🪞",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the mirror neat and tidy."
  },
  {
    "word": "picture",
    "zh": "圖片；照片",
    "emoji": "🖼️",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the picture neat and tidy."
  },
  {
    "word": "photo",
    "zh": "照片",
    "emoji": "📷",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the photo neat and tidy."
  },
  {
    "word": "camera",
    "zh": "相機",
    "emoji": "📷",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the camera neat and tidy."
  },
  {
    "word": "telephone",
    "zh": "電話",
    "emoji": "☎️",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the telephone neat and tidy."
  },
  {
    "word": "cellphone",
    "zh": "手機",
    "emoji": "📱",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the cellphone neat and tidy."
  },
  {
    "word": "computer",
    "zh": "電腦",
    "emoji": "💻",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the computer neat and tidy."
  },
  {
    "word": "keyboard",
    "zh": "鍵盤",
    "emoji": "⌨️",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the keyboard neat and tidy."
  },
  {
    "word": "screen",
    "zh": "螢幕",
    "emoji": "🖥️",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the screen neat and tidy."
  },
  {
    "word": "television",
    "zh": "電視",
    "emoji": "📺",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the television neat and tidy."
  },
  {
    "word": "radio",
    "zh": "收音機",
    "emoji": "📻",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the radio neat and tidy."
  },
  {
    "word": "refrigerator",
    "zh": "電冰箱",
    "emoji": "🧊",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the refrigerator neat and tidy."
  },
  {
    "word": "oven",
    "zh": "烤箱",
    "emoji": "🔥",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the oven neat and tidy."
  },
  {
    "word": "microwave",
    "zh": "微波爐",
    "emoji": "🍱",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the microwave neat and tidy."
  },
  {
    "word": "cup",
    "zh": "杯子",
    "emoji": "☕",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the cup neat and tidy."
  },
  {
    "word": "glass",
    "zh": "玻璃杯；玻璃",
    "emoji": "🥛",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the glass neat and tidy."
  },
  {
    "word": "bowl",
    "zh": "碗",
    "emoji": "🥣",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the bowl neat and tidy."
  },
  {
    "word": "plate",
    "zh": "盤子",
    "emoji": "🍽️",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the plate neat and tidy."
  },
  {
    "word": "spoon",
    "zh": "湯匙",
    "emoji": "🥄",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the spoon neat and tidy."
  },
  {
    "word": "fork",
    "zh": "叉子",
    "emoji": "🍴",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the fork neat and tidy."
  },
  {
    "word": "knife",
    "zh": "刀子",
    "emoji": "🔪",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the knife neat and tidy."
  },
  {
    "word": "chopsticks",
    "zh": "筷子",
    "emoji": "🥢",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the chopsticks neat and tidy."
  },
  {
    "word": "bottle",
    "zh": "瓶子",
    "emoji": "🍼",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the bottle neat and tidy."
  },
  {
    "word": "basket",
    "zh": "籃子",
    "emoji": "🧺",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the basket neat and tidy."
  },
  {
    "word": "box",
    "zh": "盒子",
    "emoji": "📦",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the box neat and tidy."
  },
  {
    "word": "bag",
    "zh": "袋子",
    "emoji": "🛍️",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the bag neat and tidy."
  },
  {
    "word": "key",
    "zh": "鑰匙",
    "emoji": "🔑",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the key neat and tidy."
  },
  {
    "word": "umbrella",
    "zh": "雨傘",
    "emoji": "☂️",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the umbrella neat and tidy."
  },
  {
    "word": "towel",
    "zh": "毛巾",
    "emoji": "🧻",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the towel neat and tidy."
  },
  {
    "word": "soap",
    "zh": "肥皂",
    "emoji": "🧼",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the soap neat and tidy."
  },
  {
    "word": "toothbrush",
    "zh": "牙刷",
    "emoji": "🪥",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the toothbrush neat and tidy."
  },
  {
    "word": "comb",
    "zh": "梳子",
    "emoji": "🪮",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the comb neat and tidy."
  },
  {
    "word": "trash",
    "zh": "垃圾",
    "emoji": "🗑️",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the trash neat and tidy."
  },
  {
    "word": "gift",
    "zh": "禮物",
    "emoji": "🎁",
    "pos": "n.",
    "cat": "home",
    "level": 1,
    "sample": "Please keep the gift neat and tidy."
  },
  {
    "word": "present",
    "zh": "禮物；現在",
    "emoji": "🎁",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the present neat and tidy."
  },
  {
    "word": "money",
    "zh": "金錢",
    "emoji": "💰",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the money neat and tidy."
  },
  {
    "word": "wallet",
    "zh": "錢包",
    "emoji": "👛",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the wallet neat and tidy."
  },
  {
    "word": "coin",
    "zh": "硬幣",
    "emoji": "🪙",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the coin neat and tidy."
  },
  {
    "word": "ticket",
    "zh": "票券",
    "emoji": "🎫",
    "pos": "n.",
    "cat": "home",
    "level": 2,
    "sample": "Please keep the ticket neat and tidy."
  },
  {
    "word": "newspaper",
    "zh": "報紙",
    "emoji": "📰",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the newspaper neat and tidy."
  },
  {
    "word": "calendar",
    "zh": "日曆；月曆",
    "emoji": "📅",
    "pos": "n.",
    "cat": "home",
    "level": 3,
    "sample": "Please keep the calendar neat and tidy."
  },
  {
    "word": "place",
    "zh": "地方；場所",
    "emoji": "📍",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the place."
  },
  {
    "word": "world",
    "zh": "世界",
    "emoji": "🌍",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the world."
  },
  {
    "word": "country",
    "zh": "國家；鄉村",
    "emoji": "🗺️",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the country."
  },
  {
    "word": "city",
    "zh": "城市",
    "emoji": "🏙️",
    "pos": "n.",
    "cat": "places",
    "level": 1,
    "sample": "Let's check the map to find the city."
  },
  {
    "word": "town",
    "zh": "城鎮",
    "emoji": "🏘️",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the town."
  },
  {
    "word": "village",
    "zh": "村莊",
    "emoji": "🏡",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the village."
  },
  {
    "word": "neighborhood",
    "zh": "社區；鄰近地區",
    "emoji": "🏘️",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the neighborhood."
  },
  {
    "word": "street",
    "zh": "街道",
    "emoji": "🛣️",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the street."
  },
  {
    "word": "road",
    "zh": "道路",
    "emoji": "🛣️",
    "pos": "n.",
    "cat": "places",
    "level": 1,
    "sample": "Let's check the map to find the road."
  },
  {
    "word": "bridge",
    "zh": "橋樑",
    "emoji": "🌉",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the bridge."
  },
  {
    "word": "corner",
    "zh": "轉角；角落",
    "emoji": "📐",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the corner."
  },
  {
    "word": "sidewalk",
    "zh": "人行道",
    "emoji": "🚶",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the sidewalk."
  },
  {
    "word": "park",
    "zh": "公園",
    "emoji": "🏞️",
    "pos": "n.",
    "cat": "places",
    "level": 1,
    "sample": "Let's check the map to find the park."
  },
  {
    "word": "zoo",
    "zh": "動物園",
    "emoji": "🦁",
    "pos": "n.",
    "cat": "places",
    "level": 1,
    "sample": "Let's check the map to find the zoo."
  },
  {
    "word": "museum",
    "zh": "博物館",
    "emoji": "🏛️",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the museum."
  },
  {
    "word": "theater",
    "zh": "劇院；電影院",
    "emoji": "🎬",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the theater."
  },
  {
    "word": "hospital",
    "zh": "醫院",
    "emoji": "🏥",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the hospital."
  },
  {
    "word": "clinic",
    "zh": "診所",
    "emoji": "🩺",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the clinic."
  },
  {
    "word": "bank",
    "zh": "銀行",
    "emoji": "🏦",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the bank."
  },
  {
    "word": "post office",
    "zh": "郵局",
    "emoji": "📮",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the post office."
  },
  {
    "word": "police station",
    "zh": "警察局",
    "emoji": "🚓",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the police station."
  },
  {
    "word": "store",
    "zh": "商店",
    "emoji": "🏪",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the store."
  },
  {
    "word": "shop",
    "zh": "店鋪",
    "emoji": "🛍️",
    "pos": "n.",
    "cat": "places",
    "level": 1,
    "sample": "Let's check the map to find the shop."
  },
  {
    "word": "market",
    "zh": "市場",
    "emoji": "🧺",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the market."
  },
  {
    "word": "supermarket",
    "zh": "超級市場",
    "emoji": "🛒",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the supermarket."
  },
  {
    "word": "bookstore",
    "zh": "書店",
    "emoji": "📚",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the bookstore."
  },
  {
    "word": "bakery",
    "zh": "麵包店",
    "emoji": "🥐",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the bakery."
  },
  {
    "word": "restaurant",
    "zh": "餐廳",
    "emoji": "🍽️",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the restaurant."
  },
  {
    "word": "department store",
    "zh": "百貨公司",
    "emoji": "🏬",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the department store."
  },
  {
    "word": "hotel",
    "zh": "飯店；旅館",
    "emoji": "🏨",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the hotel."
  },
  {
    "word": "church",
    "zh": "教堂",
    "emoji": "⛪",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the church."
  },
  {
    "word": "temple",
    "zh": "寺廟",
    "emoji": "🏯",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the temple."
  },
  {
    "word": "castle",
    "zh": "城堡",
    "emoji": "🏰",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the castle."
  },
  {
    "word": "factory",
    "zh": "工廠",
    "emoji": "🏭",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the factory."
  },
  {
    "word": "farm",
    "zh": "農場",
    "emoji": "🚜",
    "pos": "n.",
    "cat": "places",
    "level": 1,
    "sample": "Let's check the map to find the farm."
  },
  {
    "word": "station",
    "zh": "車站",
    "emoji": "🚉",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the station."
  },
  {
    "word": "airport",
    "zh": "機場",
    "emoji": "✈️",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the airport."
  },
  {
    "word": "harbor",
    "zh": "港口",
    "emoji": "⚓",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the harbor."
  },
  {
    "word": "beach",
    "zh": "海灘",
    "emoji": "🏖️",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the beach."
  },
  {
    "word": "island",
    "zh": "島嶼",
    "emoji": "🏝️",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the island."
  },
  {
    "word": "car",
    "zh": "汽車",
    "emoji": "🚗",
    "pos": "n.",
    "cat": "places",
    "level": 1,
    "sample": "Let's check the map to find the car."
  },
  {
    "word": "bus",
    "zh": "公車",
    "emoji": "🚌",
    "pos": "n.",
    "cat": "places",
    "level": 1,
    "sample": "Let's check the map to find the bus."
  },
  {
    "word": "taxi",
    "zh": "計程車",
    "emoji": "🚕",
    "pos": "n.",
    "cat": "places",
    "level": 1,
    "sample": "Let's check the map to find the taxi."
  },
  {
    "word": "train",
    "zh": "火車",
    "emoji": "🚆",
    "pos": "n.",
    "cat": "places",
    "level": 1,
    "sample": "Let's check the map to find the train."
  },
  {
    "word": "subway",
    "zh": "捷運；地鐵",
    "emoji": "🚇",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the subway."
  },
  {
    "word": "bike",
    "zh": "腳踏車",
    "emoji": "🚲",
    "pos": "n.",
    "cat": "places",
    "level": 1,
    "sample": "Let's check the map to find the bike."
  },
  {
    "word": "bicycle",
    "zh": "自行車",
    "emoji": "🚲",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the bicycle."
  },
  {
    "word": "scooter",
    "zh": "機車；滑板車",
    "emoji": "🛵",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the scooter."
  },
  {
    "word": "motorcycle",
    "zh": "摩托車",
    "emoji": "🏍️",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the motorcycle."
  },
  {
    "word": "truck",
    "zh": "卡車",
    "emoji": "🚚",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the truck."
  },
  {
    "word": "ambulance",
    "zh": "救護車",
    "emoji": "🚑",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the ambulance."
  },
  {
    "word": "airplane",
    "zh": "飛機",
    "emoji": "✈️",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the airplane."
  },
  {
    "word": "helicopter",
    "zh": "直升機",
    "emoji": "🚁",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the helicopter."
  },
  {
    "word": "ship",
    "zh": "大船；輪船",
    "emoji": "🚢",
    "pos": "n.",
    "cat": "places",
    "level": 1,
    "sample": "Let's check the map to find the ship."
  },
  {
    "word": "boat",
    "zh": "小船",
    "emoji": "⛵",
    "pos": "n.",
    "cat": "places",
    "level": 1,
    "sample": "Let's check the map to find the boat."
  },
  {
    "word": "rocket",
    "zh": "火箭",
    "emoji": "🚀",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the rocket."
  },
  {
    "word": "traffic",
    "zh": "交通",
    "emoji": "🚦",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the traffic."
  },
  {
    "word": "map",
    "zh": "地圖",
    "emoji": "🗺️",
    "pos": "n.",
    "cat": "places",
    "level": 1,
    "sample": "Let's check the map to find the map."
  },
  {
    "word": "direction",
    "zh": "方向",
    "emoji": "🧭",
    "pos": "n.",
    "cat": "places",
    "level": 3,
    "sample": "Let's check the map to find the direction."
  },
  {
    "word": "north",
    "zh": "北方",
    "emoji": "🧭",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the north."
  },
  {
    "word": "south",
    "zh": "南方",
    "emoji": "🧭",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the south."
  },
  {
    "word": "east",
    "zh": "東方",
    "emoji": "🧭",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the east."
  },
  {
    "word": "west",
    "zh": "西方",
    "emoji": "🧭",
    "pos": "n.",
    "cat": "places",
    "level": 2,
    "sample": "Let's check the map to find the west."
  },
  {
    "word": "nature",
    "zh": "大自然",
    "emoji": "🌿",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The nature is amazing today."
  },
  {
    "word": "environment",
    "zh": "環境",
    "emoji": "🌏",
    "pos": "n.",
    "cat": "nature",
    "level": 3,
    "sample": "Look outside! The environment is amazing today."
  },
  {
    "word": "earth",
    "zh": "地球；泥土",
    "emoji": "🌍",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The earth is amazing today."
  },
  {
    "word": "sky",
    "zh": "天空",
    "emoji": "🌌",
    "pos": "n.",
    "cat": "nature",
    "level": 1,
    "sample": "Look outside! The sky is amazing today."
  },
  {
    "word": "sun",
    "zh": "太陽",
    "emoji": "☀️",
    "pos": "n.",
    "cat": "nature",
    "level": 1,
    "sample": "Look outside! The sun is amazing today."
  },
  {
    "word": "moon",
    "zh": "月亮",
    "emoji": "🌙",
    "pos": "n.",
    "cat": "nature",
    "level": 1,
    "sample": "Look outside! The moon is amazing today."
  },
  {
    "word": "star",
    "zh": "星星",
    "emoji": "⭐",
    "pos": "n.",
    "cat": "nature",
    "level": 1,
    "sample": "Look outside! The star is amazing today."
  },
  {
    "word": "planet",
    "zh": "行星",
    "emoji": "🪐",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The planet is amazing today."
  },
  {
    "word": "cloud",
    "zh": "雲朵",
    "emoji": "☁️",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The cloud is amazing today."
  },
  {
    "word": "rain",
    "zh": "雨；下雨",
    "emoji": "🌧️",
    "pos": "n.",
    "cat": "nature",
    "level": 1,
    "sample": "Look outside! The rain is amazing today."
  },
  {
    "word": "snow",
    "zh": "雪；下雪",
    "emoji": "❄️",
    "pos": "n.",
    "cat": "nature",
    "level": 1,
    "sample": "Look outside! The snow is amazing today."
  },
  {
    "word": "wind",
    "zh": "風",
    "emoji": "💨",
    "pos": "n.",
    "cat": "nature",
    "level": 1,
    "sample": "Look outside! The wind is amazing today."
  },
  {
    "word": "storm",
    "zh": "暴風雨",
    "emoji": "⛈️",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The storm is amazing today."
  },
  {
    "word": "typhoon",
    "zh": "颱風",
    "emoji": "🌀",
    "pos": "n.",
    "cat": "nature",
    "level": 3,
    "sample": "Look outside! The typhoon is amazing today."
  },
  {
    "word": "thunder",
    "zh": "雷聲",
    "emoji": "⚡",
    "pos": "n.",
    "cat": "nature",
    "level": 3,
    "sample": "Look outside! The thunder is amazing today."
  },
  {
    "word": "lightning",
    "zh": "閃電",
    "emoji": "⚡",
    "pos": "n.",
    "cat": "nature",
    "level": 3,
    "sample": "Look outside! The lightning is amazing today."
  },
  {
    "word": "rainbow",
    "zh": "彩虹",
    "emoji": "🌈",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The rainbow is amazing today."
  },
  {
    "word": "fog",
    "zh": "霧",
    "emoji": "🌫️",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The fog is amazing today."
  },
  {
    "word": "weather",
    "zh": "天氣",
    "emoji": "🌦️",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The weather is amazing today."
  },
  {
    "word": "temperature",
    "zh": "溫度；氣溫",
    "emoji": "🌡️",
    "pos": "n.",
    "cat": "nature",
    "level": 3,
    "sample": "Look outside! The temperature is amazing today."
  },
  {
    "word": "sunny",
    "zh": "晴朗的",
    "emoji": "☀️",
    "pos": "adj.",
    "cat": "nature",
    "level": 1,
    "sample": "Look outside! The sunny is amazing today."
  },
  {
    "word": "cloudy",
    "zh": "多雲的",
    "emoji": "⛅",
    "pos": "adj.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The cloudy is amazing today."
  },
  {
    "word": "rainy",
    "zh": "下雨的",
    "emoji": "🌧️",
    "pos": "adj.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The rainy is amazing today."
  },
  {
    "word": "windy",
    "zh": "刮風的",
    "emoji": "🌬️",
    "pos": "adj.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The windy is amazing today."
  },
  {
    "word": "snowy",
    "zh": "下雪的",
    "emoji": "🌨️",
    "pos": "adj.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The snowy is amazing today."
  },
  {
    "word": "season",
    "zh": "季節",
    "emoji": "🍂",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The season is amazing today."
  },
  {
    "word": "spring",
    "zh": "春天",
    "emoji": "🌸",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The spring is amazing today."
  },
  {
    "word": "summer",
    "zh": "夏天",
    "emoji": "🌻",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The summer is amazing today."
  },
  {
    "word": "autumn",
    "zh": "秋天",
    "emoji": "🍁",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The autumn is amazing today."
  },
  {
    "word": "fall",
    "zh": "秋天；掉落",
    "emoji": "🍂",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The fall is amazing today."
  },
  {
    "word": "winter",
    "zh": "冬天",
    "emoji": "⛄",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The winter is amazing today."
  },
  {
    "word": "mountain",
    "zh": "高山",
    "emoji": "⛰️",
    "pos": "n.",
    "cat": "nature",
    "level": 3,
    "sample": "Look outside! The mountain is amazing today."
  },
  {
    "word": "hill",
    "zh": "小山丘",
    "emoji": "🏞️",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The hill is amazing today."
  },
  {
    "word": "river",
    "zh": "河流",
    "emoji": "🏞️",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The river is amazing today."
  },
  {
    "word": "lake",
    "zh": "湖泊",
    "emoji": "🌊",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The lake is amazing today."
  },
  {
    "word": "pond",
    "zh": "池塘",
    "emoji": "🪷",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The pond is amazing today."
  },
  {
    "word": "sea",
    "zh": "海",
    "emoji": "🌊",
    "pos": "n.",
    "cat": "nature",
    "level": 1,
    "sample": "Look outside! The sea is amazing today."
  },
  {
    "word": "ocean",
    "zh": "海洋",
    "emoji": "🌊",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The ocean is amazing today."
  },
  {
    "word": "waterfall",
    "zh": "瀑布",
    "emoji": "🏞️",
    "pos": "n.",
    "cat": "nature",
    "level": 3,
    "sample": "Look outside! The waterfall is amazing today."
  },
  {
    "word": "forest",
    "zh": "森林",
    "emoji": "🌲",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The forest is amazing today."
  },
  {
    "word": "tree",
    "zh": "樹",
    "emoji": "🌳",
    "pos": "n.",
    "cat": "nature",
    "level": 1,
    "sample": "Look outside! The tree is amazing today."
  },
  {
    "word": "flower",
    "zh": "花朵",
    "emoji": "🌸",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The flower is amazing today."
  },
  {
    "word": "grass",
    "zh": "草地",
    "emoji": "🌱",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The grass is amazing today."
  },
  {
    "word": "leaf",
    "zh": "葉子",
    "emoji": "🍃",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The leaf is amazing today."
  },
  {
    "word": "plant",
    "zh": "植物；種植",
    "emoji": "🪴",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The plant is amazing today."
  },
  {
    "word": "seed",
    "zh": "種子",
    "emoji": "🌱",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The seed is amazing today."
  },
  {
    "word": "rock",
    "zh": "岩石",
    "emoji": "🪨",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The rock is amazing today."
  },
  {
    "word": "sand",
    "zh": "沙子",
    "emoji": "🏖️",
    "pos": "n.",
    "cat": "nature",
    "level": 2,
    "sample": "Look outside! The sand is amazing today."
  },
  {
    "word": "fire",
    "zh": "火",
    "emoji": "🔥",
    "pos": "n.",
    "cat": "nature",
    "level": 1,
    "sample": "Look outside! The fire is amazing today."
  },
  {
    "word": "air",
    "zh": "空氣",
    "emoji": "💨",
    "pos": "n.",
    "cat": "nature",
    "level": 1,
    "sample": "Look outside! The air is amazing today."
  },
  {
    "word": "ice",
    "zh": "冰塊",
    "emoji": "🧊",
    "pos": "n.",
    "cat": "nature",
    "level": 1,
    "sample": "Look outside! The ice is amazing today."
  },
  {
    "word": "time",
    "zh": "時間；次數",
    "emoji": "⏰",
    "pos": "n.",
    "cat": "time",
    "level": 1,
    "sample": "Let's check the schedule for time."
  },
  {
    "word": "second",
    "zh": "秒；第二",
    "emoji": "⏱️",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for second."
  },
  {
    "word": "minute",
    "zh": "分鐘",
    "emoji": "⏱️",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for minute."
  },
  {
    "word": "hour",
    "zh": "小時",
    "emoji": "🕐",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for hour."
  },
  {
    "word": "day",
    "zh": "天；日子",
    "emoji": "📅",
    "pos": "n.",
    "cat": "time",
    "level": 1,
    "sample": "Let's check the schedule for day."
  },
  {
    "word": "week",
    "zh": "星期；週",
    "emoji": "📅",
    "pos": "n.",
    "cat": "time",
    "level": 1,
    "sample": "Let's check the schedule for week."
  },
  {
    "word": "weekend",
    "zh": "週末",
    "emoji": "🎉",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for weekend."
  },
  {
    "word": "month",
    "zh": "月份",
    "emoji": "🗓️",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for month."
  },
  {
    "word": "year",
    "zh": "年",
    "emoji": "📆",
    "pos": "n.",
    "cat": "time",
    "level": 1,
    "sample": "Let's check the schedule for year."
  },
  {
    "word": "today",
    "zh": "今天",
    "emoji": "📅",
    "pos": "n.",
    "cat": "time",
    "level": 1,
    "sample": "Let's check the schedule for today."
  },
  {
    "word": "tomorrow",
    "zh": "明天",
    "emoji": "🌅",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for tomorrow."
  },
  {
    "word": "yesterday",
    "zh": "昨天",
    "emoji": "⏮️",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for yesterday."
  },
  {
    "word": "morning",
    "zh": "早上",
    "emoji": "🌄",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for morning."
  },
  {
    "word": "noon",
    "zh": "中午",
    "emoji": "☀️",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for noon."
  },
  {
    "word": "afternoon",
    "zh": "下午",
    "emoji": "🌇",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for afternoon."
  },
  {
    "word": "evening",
    "zh": "傍晚",
    "emoji": "🌆",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for evening."
  },
  {
    "word": "night",
    "zh": "夜晚",
    "emoji": "🌃",
    "pos": "n.",
    "cat": "time",
    "level": 1,
    "sample": "Let's check the schedule for night."
  },
  {
    "word": "midnight",
    "zh": "午夜",
    "emoji": "🕛",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for midnight."
  },
  {
    "word": "Monday",
    "zh": "星期一",
    "emoji": "📅",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for Monday."
  },
  {
    "word": "Tuesday",
    "zh": "星期二",
    "emoji": "📅",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for Tuesday."
  },
  {
    "word": "Wednesday",
    "zh": "星期三",
    "emoji": "📅",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for Wednesday."
  },
  {
    "word": "Thursday",
    "zh": "星期四",
    "emoji": "📅",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for Thursday."
  },
  {
    "word": "Friday",
    "zh": "星期五",
    "emoji": "📅",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for Friday."
  },
  {
    "word": "Saturday",
    "zh": "星期六",
    "emoji": "📅",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for Saturday."
  },
  {
    "word": "Sunday",
    "zh": "星期日",
    "emoji": "📅",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for Sunday."
  },
  {
    "word": "January",
    "zh": "一月",
    "emoji": "🗓️",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for January."
  },
  {
    "word": "February",
    "zh": "二月",
    "emoji": "🗓️",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for February."
  },
  {
    "word": "March",
    "zh": "三月",
    "emoji": "🗓️",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for March."
  },
  {
    "word": "April",
    "zh": "四月",
    "emoji": "🗓️",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for April."
  },
  {
    "word": "May",
    "zh": "五月",
    "emoji": "🗓️",
    "pos": "n.",
    "cat": "time",
    "level": 1,
    "sample": "Let's check the schedule for May."
  },
  {
    "word": "June",
    "zh": "六月",
    "emoji": "🗓️",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for June."
  },
  {
    "word": "July",
    "zh": "七月",
    "emoji": "🗓️",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for July."
  },
  {
    "word": "August",
    "zh": "八月",
    "emoji": "🗓️",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for August."
  },
  {
    "word": "September",
    "zh": "九月",
    "emoji": "🗓️",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for September."
  },
  {
    "word": "October",
    "zh": "十月",
    "emoji": "🗓️",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for October."
  },
  {
    "word": "November",
    "zh": "十一月",
    "emoji": "🗓️",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for November."
  },
  {
    "word": "December",
    "zh": "十二月",
    "emoji": "🗓️",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for December."
  },
  {
    "word": "birthday",
    "zh": "生日",
    "emoji": "🎂",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for birthday."
  },
  {
    "word": "holiday",
    "zh": "假日；節日",
    "emoji": "🎊",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for holiday."
  },
  {
    "word": "vacation",
    "zh": "假期",
    "emoji": "✈️",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for vacation."
  },
  {
    "word": "festival",
    "zh": "節慶",
    "emoji": "🏮",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for festival."
  },
  {
    "word": "Christmas",
    "zh": "聖誕節",
    "emoji": "🎄",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for Christmas."
  },
  {
    "word": "zero",
    "zh": "零",
    "emoji": "0️⃣",
    "pos": "n.",
    "cat": "time",
    "level": 1,
    "sample": "Let's check the schedule for zero."
  },
  {
    "word": "eleven",
    "zh": "十一",
    "emoji": "🔢",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for eleven."
  },
  {
    "word": "twelve",
    "zh": "十二",
    "emoji": "🔢",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for twelve."
  },
  {
    "word": "thirteen",
    "zh": "十三",
    "emoji": "🔢",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for thirteen."
  },
  {
    "word": "fifteen",
    "zh": "十五",
    "emoji": "🔢",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for fifteen."
  },
  {
    "word": "twenty",
    "zh": "二十",
    "emoji": "🔢",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for twenty."
  },
  {
    "word": "thirty",
    "zh": "三十",
    "emoji": "🔢",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for thirty."
  },
  {
    "word": "forty",
    "zh": "四十",
    "emoji": "🔢",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for forty."
  },
  {
    "word": "fifty",
    "zh": "五十",
    "emoji": "🔢",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for fifty."
  },
  {
    "word": "hundred",
    "zh": "百",
    "emoji": "💯",
    "pos": "n.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for hundred."
  },
  {
    "word": "thousand",
    "zh": "千",
    "emoji": "🔢",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for thousand."
  },
  {
    "word": "million",
    "zh": "百萬",
    "emoji": "💰",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for million."
  },
  {
    "word": "first",
    "zh": "第一",
    "emoji": "🥇",
    "pos": "adj.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for first."
  },
  {
    "word": "third",
    "zh": "第三",
    "emoji": "🥉",
    "pos": "adj.",
    "cat": "time",
    "level": 2,
    "sample": "Let's check the schedule for third."
  },
  {
    "word": "quarter",
    "zh": "四分之一；一刻鐘",
    "emoji": "🕒",
    "pos": "n.",
    "cat": "time",
    "level": 3,
    "sample": "Let's check the schedule for quarter."
  },
  {
    "word": "clothes",
    "zh": "衣服（總稱）",
    "emoji": "👕",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That clothes looks very nice on you."
  },
  {
    "word": "shirt",
    "zh": "襯衫",
    "emoji": "👔",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That shirt looks very nice on you."
  },
  {
    "word": "T-shirt",
    "zh": "T恤",
    "emoji": "👕",
    "pos": "n.",
    "cat": "clothes",
    "level": 1,
    "sample": "That T-shirt looks very nice on you."
  },
  {
    "word": "jacket",
    "zh": "夾克；外套",
    "emoji": "🧥",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That jacket looks very nice on you."
  },
  {
    "word": "coat",
    "zh": "大衣；外套",
    "emoji": "🧥",
    "pos": "n.",
    "cat": "clothes",
    "level": 1,
    "sample": "That coat looks very nice on you."
  },
  {
    "word": "sweater",
    "zh": "毛衣",
    "emoji": "🧶",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That sweater looks very nice on you."
  },
  {
    "word": "dress",
    "zh": "洋裝",
    "emoji": "👗",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That dress looks very nice on you."
  },
  {
    "word": "skirt",
    "zh": "裙子",
    "emoji": "👗",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That skirt looks very nice on you."
  },
  {
    "word": "pants",
    "zh": "長褲",
    "emoji": "👖",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That pants looks very nice on you."
  },
  {
    "word": "jeans",
    "zh": "牛仔褲",
    "emoji": "👖",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That jeans looks very nice on you."
  },
  {
    "word": "shorts",
    "zh": "短褲",
    "emoji": "🩳",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That shorts looks very nice on you."
  },
  {
    "word": "pajamas",
    "zh": "睡衣",
    "emoji": "🛌",
    "pos": "n.",
    "cat": "clothes",
    "level": 3,
    "sample": "That pajamas looks very nice on you."
  },
  {
    "word": "raincoat",
    "zh": "雨衣",
    "emoji": "🧥",
    "pos": "n.",
    "cat": "clothes",
    "level": 3,
    "sample": "That raincoat looks very nice on you."
  },
  {
    "word": "hat",
    "zh": "帽子",
    "emoji": "🎩",
    "pos": "n.",
    "cat": "clothes",
    "level": 1,
    "sample": "That hat looks very nice on you."
  },
  {
    "word": "cap",
    "zh": "鴨舌帽",
    "emoji": "🧢",
    "pos": "n.",
    "cat": "clothes",
    "level": 1,
    "sample": "That cap looks very nice on you."
  },
  {
    "word": "scarf",
    "zh": "圍巾",
    "emoji": "🧣",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That scarf looks very nice on you."
  },
  {
    "word": "gloves",
    "zh": "手套",
    "emoji": "🧤",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That gloves looks very nice on you."
  },
  {
    "word": "belt",
    "zh": "皮帶",
    "emoji": "👖",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That belt looks very nice on you."
  },
  {
    "word": "pocket",
    "zh": "口袋",
    "emoji": "👖",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That pocket looks very nice on you."
  },
  {
    "word": "button",
    "zh": "鈕扣；按鈕",
    "emoji": "🔘",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That button looks very nice on you."
  },
  {
    "word": "shoe",
    "zh": "鞋子",
    "emoji": "👟",
    "pos": "n.",
    "cat": "clothes",
    "level": 1,
    "sample": "That shoe looks very nice on you."
  },
  {
    "word": "sneakers",
    "zh": "運動鞋",
    "emoji": "👟",
    "pos": "n.",
    "cat": "clothes",
    "level": 3,
    "sample": "That sneakers looks very nice on you."
  },
  {
    "word": "boots",
    "zh": "靴子",
    "emoji": "🥾",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That boots looks very nice on you."
  },
  {
    "word": "sandals",
    "zh": "涼鞋",
    "emoji": "🩴",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That sandals looks very nice on you."
  },
  {
    "word": "slippers",
    "zh": "拖鞋",
    "emoji": "🩴",
    "pos": "n.",
    "cat": "clothes",
    "level": 3,
    "sample": "That slippers looks very nice on you."
  },
  {
    "word": "sock",
    "zh": "襪子",
    "emoji": "🧦",
    "pos": "n.",
    "cat": "clothes",
    "level": 1,
    "sample": "That sock looks very nice on you."
  },
  {
    "word": "glasses",
    "zh": "眼鏡",
    "emoji": "👓",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That glasses looks very nice on you."
  },
  {
    "word": "watch",
    "zh": "手錶；觀看",
    "emoji": "⌚",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That watch looks very nice on you."
  },
  {
    "word": "ring",
    "zh": "戒指；響鈴",
    "emoji": "💍",
    "pos": "n.",
    "cat": "clothes",
    "level": 2,
    "sample": "That ring looks very nice on you."
  },
  {
    "word": "necklace",
    "zh": "項鍊",
    "emoji": "📿",
    "pos": "n.",
    "cat": "clothes",
    "level": 3,
    "sample": "That necklace looks very nice on you."
  },
  {
    "word": "color",
    "zh": "顏色",
    "emoji": "🎨",
    "pos": "n.",
    "cat": "clothes",
    "level": 1,
    "sample": "That color looks very nice on you."
  },
  {
    "word": "red",
    "zh": "紅色",
    "emoji": "🔴",
    "pos": "adj.",
    "cat": "clothes",
    "level": 1,
    "sample": "That red looks very nice on you."
  },
  {
    "word": "blue",
    "zh": "藍色",
    "emoji": "🔵",
    "pos": "adj.",
    "cat": "clothes",
    "level": 1,
    "sample": "That blue looks very nice on you."
  },
  {
    "word": "yellow",
    "zh": "黃色",
    "emoji": "🟡",
    "pos": "adj.",
    "cat": "clothes",
    "level": 2,
    "sample": "That yellow looks very nice on you."
  },
  {
    "word": "green",
    "zh": "綠色",
    "emoji": "🟢",
    "pos": "adj.",
    "cat": "clothes",
    "level": 1,
    "sample": "That green looks very nice on you."
  },
  {
    "word": "purple",
    "zh": "紫色",
    "emoji": "🟣",
    "pos": "adj.",
    "cat": "clothes",
    "level": 2,
    "sample": "That purple looks very nice on you."
  },
  {
    "word": "pink",
    "zh": "粉紅色",
    "emoji": "🩷",
    "pos": "adj.",
    "cat": "clothes",
    "level": 1,
    "sample": "That pink looks very nice on you."
  },
  {
    "word": "brown",
    "zh": "棕色；咖啡色",
    "emoji": "🟤",
    "pos": "adj.",
    "cat": "clothes",
    "level": 2,
    "sample": "That brown looks very nice on you."
  },
  {
    "word": "black",
    "zh": "黑色",
    "emoji": "⚫",
    "pos": "adj.",
    "cat": "clothes",
    "level": 1,
    "sample": "That black looks very nice on you."
  },
  {
    "word": "white",
    "zh": "白色",
    "emoji": "⚪",
    "pos": "adj.",
    "cat": "clothes",
    "level": 1,
    "sample": "That white looks very nice on you."
  },
  {
    "word": "gray",
    "zh": "灰色",
    "emoji": "🩶",
    "pos": "adj.",
    "cat": "clothes",
    "level": 2,
    "sample": "That gray looks very nice on you."
  },
  {
    "word": "golden",
    "zh": "金色的",
    "emoji": "🥇",
    "pos": "adj.",
    "cat": "clothes",
    "level": 2,
    "sample": "That golden looks very nice on you."
  },
  {
    "word": "silver",
    "zh": "銀色的",
    "emoji": "🥈",
    "pos": "adj.",
    "cat": "clothes",
    "level": 2,
    "sample": "That silver looks very nice on you."
  },
  {
    "word": "sport",
    "zh": "運動",
    "emoji": "🏅",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing sport with friends is so much fun."
  },
  {
    "word": "game",
    "zh": "遊戲；比賽",
    "emoji": "🎮",
    "pos": "n.",
    "cat": "sports",
    "level": 1,
    "sample": "Playing game with friends is so much fun."
  },
  {
    "word": "ball",
    "zh": "球",
    "emoji": "⚽",
    "pos": "n.",
    "cat": "sports",
    "level": 1,
    "sample": "Playing ball with friends is so much fun."
  },
  {
    "word": "baseball",
    "zh": "棒球",
    "emoji": "⚾",
    "pos": "n.",
    "cat": "sports",
    "level": 3,
    "sample": "Playing baseball with friends is so much fun."
  },
  {
    "word": "basketball",
    "zh": "籃球",
    "emoji": "🏀",
    "pos": "n.",
    "cat": "sports",
    "level": 3,
    "sample": "Playing basketball with friends is so much fun."
  },
  {
    "word": "soccer",
    "zh": "足球",
    "emoji": "⚽",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing soccer with friends is so much fun."
  },
  {
    "word": "football",
    "zh": "美式足球；足球",
    "emoji": "🏈",
    "pos": "n.",
    "cat": "sports",
    "level": 3,
    "sample": "Playing football with friends is so much fun."
  },
  {
    "word": "tennis",
    "zh": "網球",
    "emoji": "🎾",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing tennis with friends is so much fun."
  },
  {
    "word": "badminton",
    "zh": "羽毛球",
    "emoji": "🏸",
    "pos": "n.",
    "cat": "sports",
    "level": 3,
    "sample": "Playing badminton with friends is so much fun."
  },
  {
    "word": "volleyball",
    "zh": "排球",
    "emoji": "🏐",
    "pos": "n.",
    "cat": "sports",
    "level": 3,
    "sample": "Playing volleyball with friends is so much fun."
  },
  {
    "word": "dodgeball",
    "zh": "躲避球",
    "emoji": "🏐",
    "pos": "n.",
    "cat": "sports",
    "level": 3,
    "sample": "Playing dodgeball with friends is so much fun."
  },
  {
    "word": "ping-pong",
    "zh": "桌球",
    "emoji": "🏓",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing ping-pong with friends is so much fun."
  },
  {
    "word": "swimming",
    "zh": "游泳",
    "emoji": "🏊",
    "pos": "n.",
    "cat": "sports",
    "level": 3,
    "sample": "Playing swimming with friends is so much fun."
  },
  {
    "word": "jogging",
    "zh": "慢跑",
    "emoji": "🏃",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing jogging with friends is so much fun."
  },
  {
    "word": "hiking",
    "zh": "健行；爬山",
    "emoji": "🥾",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing hiking with friends is so much fun."
  },
  {
    "word": "camping",
    "zh": "露營",
    "emoji": "⛺",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing camping with friends is so much fun."
  },
  {
    "word": "fishing",
    "zh": "釣魚",
    "emoji": "🎣",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing fishing with friends is so much fun."
  },
  {
    "word": "skating",
    "zh": "溜冰；滑冰",
    "emoji": "⛸️",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing skating with friends is so much fun."
  },
  {
    "word": "surfing",
    "zh": "衝浪",
    "emoji": "🏄",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing surfing with friends is so much fun."
  },
  {
    "word": "team",
    "zh": "隊伍",
    "emoji": "🤝",
    "pos": "n.",
    "cat": "sports",
    "level": 1,
    "sample": "Playing team with friends is so much fun."
  },
  {
    "word": "race",
    "zh": "賽跑；競賽",
    "emoji": "🏁",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing race with friends is so much fun."
  },
  {
    "word": "champion",
    "zh": "冠軍",
    "emoji": "🏆",
    "pos": "n.",
    "cat": "sports",
    "level": 3,
    "sample": "Playing champion with friends is so much fun."
  },
  {
    "word": "hobby",
    "zh": "嗜好；興趣",
    "emoji": "🎨",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing hobby with friends is so much fun."
  },
  {
    "word": "toy",
    "zh": "玩具",
    "emoji": "🧸",
    "pos": "n.",
    "cat": "sports",
    "level": 1,
    "sample": "Playing toy with friends is so much fun."
  },
  {
    "word": "doll",
    "zh": "洋娃娃",
    "emoji": "🪆",
    "pos": "n.",
    "cat": "sports",
    "level": 1,
    "sample": "Playing doll with friends is so much fun."
  },
  {
    "word": "robot",
    "zh": "機器人",
    "emoji": "🤖",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing robot with friends is so much fun."
  },
  {
    "word": "kite",
    "zh": "風箏",
    "emoji": "🪁",
    "pos": "n.",
    "cat": "sports",
    "level": 1,
    "sample": "Playing kite with friends is so much fun."
  },
  {
    "word": "puzzle",
    "zh": "拼圖；謎題",
    "emoji": "🧩",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing puzzle with friends is so much fun."
  },
  {
    "word": "balloon",
    "zh": "氣球",
    "emoji": "🎈",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing balloon with friends is so much fun."
  },
  {
    "word": "swing",
    "zh": "盪鞦韆",
    "emoji": "🛝",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing swing with friends is so much fun."
  },
  {
    "word": "slide",
    "zh": "溜滑梯",
    "emoji": "🛝",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing slide with friends is so much fun."
  },
  {
    "word": "picnic",
    "zh": "野餐",
    "emoji": "🧺",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing picnic with friends is so much fun."
  },
  {
    "word": "party",
    "zh": "派對",
    "emoji": "🥳",
    "pos": "n.",
    "cat": "sports",
    "level": 1,
    "sample": "Playing party with friends is so much fun."
  },
  {
    "word": "movie",
    "zh": "電影",
    "emoji": "🎬",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing movie with friends is so much fun."
  },
  {
    "word": "cartoon",
    "zh": "卡通",
    "emoji": "📺",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing cartoon with friends is so much fun."
  },
  {
    "word": "comic",
    "zh": "漫畫",
    "emoji": "📖",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing comic with friends is so much fun."
  },
  {
    "word": "song",
    "zh": "歌曲",
    "emoji": "🎶",
    "pos": "n.",
    "cat": "sports",
    "level": 1,
    "sample": "Playing song with friends is so much fun."
  },
  {
    "word": "piano",
    "zh": "鋼琴",
    "emoji": "🎹",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing piano with friends is so much fun."
  },
  {
    "word": "guitar",
    "zh": "吉他",
    "emoji": "🎸",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing guitar with friends is so much fun."
  },
  {
    "word": "violin",
    "zh": "小提琴",
    "emoji": "🎻",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing violin with friends is so much fun."
  },
  {
    "word": "drum",
    "zh": "鼓",
    "emoji": "🥁",
    "pos": "n.",
    "cat": "sports",
    "level": 1,
    "sample": "Playing drum with friends is so much fun."
  },
  {
    "word": "flute",
    "zh": "長笛",
    "emoji": "🪈",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing flute with friends is so much fun."
  },
  {
    "word": "concert",
    "zh": "音樂會",
    "emoji": "🎼",
    "pos": "n.",
    "cat": "sports",
    "level": 2,
    "sample": "Playing concert with friends is so much fun."
  },
  {
    "word": "adventure",
    "zh": "冒險",
    "emoji": "🗺️",
    "pos": "n.",
    "cat": "sports",
    "level": 3,
    "sample": "Playing adventure with friends is so much fun."
  },
  {
    "word": "treasure",
    "zh": "寶藏",
    "emoji": "💎",
    "pos": "n.",
    "cat": "sports",
    "level": 3,
    "sample": "Playing treasure with friends is so much fun."
  },
  {
    "word": "run",
    "zh": "跑",
    "emoji": "🏃",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to run together!"
  },
  {
    "word": "walk",
    "zh": "走",
    "emoji": "🚶",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to walk together!"
  },
  {
    "word": "jump",
    "zh": "跳",
    "emoji": "🦘",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to jump together!"
  },
  {
    "word": "fly",
    "zh": "飛",
    "emoji": "🕊️",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to fly together!"
  },
  {
    "word": "swim",
    "zh": "游泳",
    "emoji": "🏊",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to swim together!"
  },
  {
    "word": "climb",
    "zh": "攀爬",
    "emoji": "🧗",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to climb together!"
  },
  {
    "word": "ride",
    "zh": "騎乘",
    "emoji": "🚲",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to ride together!"
  },
  {
    "word": "drive",
    "zh": "開車",
    "emoji": "🚗",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to drive together!"
  },
  {
    "word": "eat",
    "zh": "吃",
    "emoji": "🍽️",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to eat together!"
  },
  {
    "word": "sleep",
    "zh": "睡覺",
    "emoji": "😴",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to sleep together!"
  },
  {
    "word": "wake",
    "zh": "醒來",
    "emoji": "⏰",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to wake together!"
  },
  {
    "word": "read",
    "zh": "閱讀",
    "emoji": "📖",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to read together!"
  },
  {
    "word": "write",
    "zh": "寫",
    "emoji": "✍️",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to write together!"
  },
  {
    "word": "draw",
    "zh": "畫畫",
    "emoji": "🎨",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to draw together!"
  },
  {
    "word": "paint",
    "zh": "彩繪；油漆",
    "emoji": "🖌️",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to paint together!"
  },
  {
    "word": "sing",
    "zh": "唱歌",
    "emoji": "🎤",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to sing together!"
  },
  {
    "word": "dance",
    "zh": "跳舞",
    "emoji": "💃",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to dance together!"
  },
  {
    "word": "play",
    "zh": "玩；演奏",
    "emoji": "🎮",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to play together!"
  },
  {
    "word": "study",
    "zh": "學習；讀書",
    "emoji": "📚",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to study together!"
  },
  {
    "word": "learn",
    "zh": "學習",
    "emoji": "💡",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to learn together!"
  },
  {
    "word": "teach",
    "zh": "教導",
    "emoji": "👩‍🏫",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to teach together!"
  },
  {
    "word": "think",
    "zh": "思考；認為",
    "emoji": "🤔",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to think together!"
  },
  {
    "word": "know",
    "zh": "知道；認識",
    "emoji": "🧠",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to know together!"
  },
  {
    "word": "understand",
    "zh": "理解；明白",
    "emoji": "💡",
    "pos": "v.",
    "cat": "verbs",
    "level": 3,
    "sample": "Let's practice how to understand together!"
  },
  {
    "word": "remember",
    "zh": "記得",
    "emoji": "🧠",
    "pos": "v.",
    "cat": "verbs",
    "level": 3,
    "sample": "Let's practice how to remember together!"
  },
  {
    "word": "forget",
    "zh": "忘記",
    "emoji": "😅",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to forget together!"
  },
  {
    "word": "believe",
    "zh": "相信",
    "emoji": "✨",
    "pos": "v.",
    "cat": "verbs",
    "level": 3,
    "sample": "Let's practice how to believe together!"
  },
  {
    "word": "decide",
    "zh": "決定",
    "emoji": "⚖️",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to decide together!"
  },
  {
    "word": "choose",
    "zh": "選擇",
    "emoji": "✅",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to choose together!"
  },
  {
    "word": "practice",
    "zh": "練習",
    "emoji": "🎯",
    "pos": "v.",
    "cat": "verbs",
    "level": 3,
    "sample": "Let's practice how to practice together!"
  },
  {
    "word": "prepare",
    "zh": "準備",
    "emoji": "🎒",
    "pos": "v.",
    "cat": "verbs",
    "level": 3,
    "sample": "Let's practice how to prepare together!"
  },
  {
    "word": "finish",
    "zh": "完成",
    "emoji": "🏁",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to finish together!"
  },
  {
    "word": "begin",
    "zh": "開始",
    "emoji": "▶️",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to begin together!"
  },
  {
    "word": "start",
    "zh": "開始；啟動",
    "emoji": "🚀",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to start together!"
  },
  {
    "word": "stop",
    "zh": "停止",
    "emoji": "🛑",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to stop together!"
  },
  {
    "word": "wait",
    "zh": "等待",
    "emoji": "⏳",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to wait together!"
  },
  {
    "word": "hurry",
    "zh": "趕快；匆忙",
    "emoji": "💨",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to hurry together!"
  },
  {
    "word": "arrive",
    "zh": "到達",
    "emoji": "📍",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to arrive together!"
  },
  {
    "word": "leave",
    "zh": "離開",
    "emoji": "🚪",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to leave together!"
  },
  {
    "word": "visit",
    "zh": "拜訪；參觀",
    "emoji": "🧳",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to visit together!"
  },
  {
    "word": "travel",
    "zh": "旅行",
    "emoji": "✈️",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to travel together!"
  },
  {
    "word": "explore",
    "zh": "探索",
    "emoji": "🧭",
    "pos": "v.",
    "cat": "verbs",
    "level": 3,
    "sample": "Let's practice how to explore together!"
  },
  {
    "word": "discover",
    "zh": "發現",
    "emoji": "🔍",
    "pos": "v.",
    "cat": "verbs",
    "level": 3,
    "sample": "Let's practice how to discover together!"
  },
  {
    "word": "listen",
    "zh": "聆聽",
    "emoji": "👂",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to listen together!"
  },
  {
    "word": "hear",
    "zh": "聽見",
    "emoji": "👂",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to hear together!"
  },
  {
    "word": "speak",
    "zh": "說（語言）",
    "emoji": "🗣️",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to speak together!"
  },
  {
    "word": "talk",
    "zh": "談話",
    "emoji": "💬",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to talk together!"
  },
  {
    "word": "tell",
    "zh": "告訴",
    "emoji": "💬",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to tell together!"
  },
  {
    "word": "ask",
    "zh": "詢問",
    "emoji": "❓",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to ask together!"
  },
  {
    "word": "explain",
    "zh": "解釋",
    "emoji": "📝",
    "pos": "v.",
    "cat": "verbs",
    "level": 3,
    "sample": "Let's practice how to explain together!"
  },
  {
    "word": "discuss",
    "zh": "討論",
    "emoji": "🗣️",
    "pos": "v.",
    "cat": "verbs",
    "level": 3,
    "sample": "Let's practice how to discuss together!"
  },
  {
    "word": "shout",
    "zh": "大喊",
    "emoji": "📢",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to shout together!"
  },
  {
    "word": "whisper",
    "zh": "小聲說；耳語",
    "emoji": "🤫",
    "pos": "v.",
    "cat": "verbs",
    "level": 3,
    "sample": "Let's practice how to whisper together!"
  },
  {
    "word": "laugh",
    "zh": "大笑",
    "emoji": "😂",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to laugh together!"
  },
  {
    "word": "cry",
    "zh": "哭泣",
    "emoji": "😢",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to cry together!"
  },
  {
    "word": "look",
    "zh": "看",
    "emoji": "👀",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to look together!"
  },
  {
    "word": "see",
    "zh": "看見",
    "emoji": "👁️",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to see together!"
  },
  {
    "word": "find",
    "zh": "找到",
    "emoji": "🔍",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to find together!"
  },
  {
    "word": "search",
    "zh": "搜尋",
    "emoji": "🔎",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to search together!"
  },
  {
    "word": "open",
    "zh": "打開",
    "emoji": "📂",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to open together!"
  },
  {
    "word": "close",
    "zh": "關閉",
    "emoji": "🚪",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to close together!"
  },
  {
    "word": "push",
    "zh": "推",
    "emoji": "👐",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to push together!"
  },
  {
    "word": "pull",
    "zh": "拉",
    "emoji": "🪢",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to pull together!"
  },
  {
    "word": "carry",
    "zh": "搬運；攜帶",
    "emoji": "📦",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to carry together!"
  },
  {
    "word": "hold",
    "zh": "握住；舉行",
    "emoji": "🤝",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to hold together!"
  },
  {
    "word": "catch",
    "zh": "接住；抓住",
    "emoji": "🧤",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to catch together!"
  },
  {
    "word": "throw",
    "zh": "丟；投擲",
    "emoji": "⚾",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to throw together!"
  },
  {
    "word": "kick",
    "zh": "踢",
    "emoji": "⚽",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to kick together!"
  },
  {
    "word": "hit",
    "zh": "打擊",
    "emoji": "🏏",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to hit together!"
  },
  {
    "word": "cut",
    "zh": "切；剪",
    "emoji": "✂️",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to cut together!"
  },
  {
    "word": "build",
    "zh": "建造",
    "emoji": "🏗️",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to build together!"
  },
  {
    "word": "create",
    "zh": "創造",
    "emoji": "✨",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to create together!"
  },
  {
    "word": "fix",
    "zh": "修理",
    "emoji": "🔧",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to fix together!"
  },
  {
    "word": "break",
    "zh": "打破；休息",
    "emoji": "💥",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to break together!"
  },
  {
    "word": "wash",
    "zh": "清洗",
    "emoji": "🧼",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to wash together!"
  },
  {
    "word": "clean",
    "zh": "打掃；乾淨的",
    "emoji": "🧹",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to clean together!"
  },
  {
    "word": "sweep",
    "zh": "掃地",
    "emoji": "🧹",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to sweep together!"
  },
  {
    "word": "brush",
    "zh": "刷",
    "emoji": "🪥",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to brush together!"
  },
  {
    "word": "wear",
    "zh": "穿戴",
    "emoji": "👕",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to wear together!"
  },
  {
    "word": "buy",
    "zh": "買",
    "emoji": "🛒",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to buy together!"
  },
  {
    "word": "sell",
    "zh": "賣",
    "emoji": "🏷️",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to sell together!"
  },
  {
    "word": "pay",
    "zh": "付款",
    "emoji": "💳",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to pay together!"
  },
  {
    "word": "cost",
    "zh": "花費",
    "emoji": "💰",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to cost together!"
  },
  {
    "word": "save",
    "zh": "節省；拯救",
    "emoji": "🏦",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to save together!"
  },
  {
    "word": "spend",
    "zh": "花費（時間／金錢）",
    "emoji": "💸",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to spend together!"
  },
  {
    "word": "share",
    "zh": "分享",
    "emoji": "🤝",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to share together!"
  },
  {
    "word": "help",
    "zh": "幫助",
    "emoji": "🆘",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to help together!"
  },
  {
    "word": "protect",
    "zh": "保護",
    "emoji": "🛡️",
    "pos": "v.",
    "cat": "verbs",
    "level": 3,
    "sample": "Let's practice how to protect together!"
  },
  {
    "word": "recycle",
    "zh": "回收再利用",
    "emoji": "♻️",
    "pos": "v.",
    "cat": "verbs",
    "level": 3,
    "sample": "Let's practice how to recycle together!"
  },
  {
    "word": "celebrate",
    "zh": "慶祝",
    "emoji": "🎉",
    "pos": "v.",
    "cat": "verbs",
    "level": 3,
    "sample": "Let's practice how to celebrate together!"
  },
  {
    "word": "invite",
    "zh": "邀請",
    "emoji": "💌",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to invite together!"
  },
  {
    "word": "promise",
    "zh": "承諾；答應",
    "emoji": "🤞",
    "pos": "v.",
    "cat": "verbs",
    "level": 3,
    "sample": "Let's practice how to promise together!"
  },
  {
    "word": "borrow",
    "zh": "借入",
    "emoji": "📖",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to borrow together!"
  },
  {
    "word": "lend",
    "zh": "借出",
    "emoji": "🤝",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to lend together!"
  },
  {
    "word": "give",
    "zh": "給予",
    "emoji": "🎁",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to give together!"
  },
  {
    "word": "receive",
    "zh": "收到",
    "emoji": "📬",
    "pos": "v.",
    "cat": "verbs",
    "level": 3,
    "sample": "Let's practice how to receive together!"
  },
  {
    "word": "send",
    "zh": "寄送",
    "emoji": "📤",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to send together!"
  },
  {
    "word": "bring",
    "zh": "帶來",
    "emoji": "🎒",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to bring together!"
  },
  {
    "word": "take",
    "zh": "拿；搭乘",
    "emoji": "✋",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to take together!"
  },
  {
    "word": "make",
    "zh": "製作",
    "emoji": "🛠️",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to make together!"
  },
  {
    "word": "keep",
    "zh": "保持；保存",
    "emoji": "🔒",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to keep together!"
  },
  {
    "word": "grow",
    "zh": "成長；種植",
    "emoji": "🌱",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to grow together!"
  },
  {
    "word": "change",
    "zh": "改變",
    "emoji": "🔄",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to change together!"
  },
  {
    "word": "move",
    "zh": "移動；搬家",
    "emoji": "🚚",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to move together!"
  },
  {
    "word": "follow",
    "zh": "跟隨",
    "emoji": "👣",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to follow together!"
  },
  {
    "word": "win",
    "zh": "贏得",
    "emoji": "🏆",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to win together!"
  },
  {
    "word": "lose",
    "zh": "輸掉；遺失",
    "emoji": "📉",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to lose together!"
  },
  {
    "word": "try",
    "zh": "嘗試",
    "emoji": "💪",
    "pos": "v.",
    "cat": "verbs",
    "level": 1,
    "sample": "Let's practice how to try together!"
  },
  {
    "word": "enjoy",
    "zh": "享受；喜愛",
    "emoji": "😊",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to enjoy together!"
  },
  {
    "word": "hope",
    "zh": "希望",
    "emoji": "🌟",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to hope together!"
  },
  {
    "word": "wish",
    "zh": "許願；希望",
    "emoji": "🌠",
    "pos": "v.",
    "cat": "verbs",
    "level": 2,
    "sample": "Let's practice how to wish together!"
  },
  {
    "word": "big",
    "zh": "大的",
    "emoji": "🐘",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really big!"
  },
  {
    "word": "small",
    "zh": "小的",
    "emoji": "🐜",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really small!"
  },
  {
    "word": "large",
    "zh": "寬大的",
    "emoji": "🏟️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really large!"
  },
  {
    "word": "tiny",
    "zh": "微小的",
    "emoji": "🔍",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really tiny!"
  },
  {
    "word": "huge",
    "zh": "巨大的",
    "emoji": "🐋",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really huge!"
  },
  {
    "word": "tall",
    "zh": "高的",
    "emoji": "🦒",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really tall!"
  },
  {
    "word": "short",
    "zh": "矮的；短的",
    "emoji": "📏",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really short!"
  },
  {
    "word": "long",
    "zh": "長的",
    "emoji": "📏",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really long!"
  },
  {
    "word": "high",
    "zh": "高的（位置）",
    "emoji": "⛰️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really high!"
  },
  {
    "word": "low",
    "zh": "低的",
    "emoji": "⬇️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really low!"
  },
  {
    "word": "wide",
    "zh": "寬的",
    "emoji": "↔️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really wide!"
  },
  {
    "word": "narrow",
    "zh": "窄的",
    "emoji": "↕️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really narrow!"
  },
  {
    "word": "heavy",
    "zh": "重的",
    "emoji": "🏋️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really heavy!"
  },
  {
    "word": "thick",
    "zh": "厚的",
    "emoji": "📚",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really thick!"
  },
  {
    "word": "thin",
    "zh": "薄的；瘦的",
    "emoji": "📄",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really thin!"
  },
  {
    "word": "fat",
    "zh": "胖的",
    "emoji": "🐷",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really fat!"
  },
  {
    "word": "strong",
    "zh": "強壯的",
    "emoji": "💪",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really strong!"
  },
  {
    "word": "weak",
    "zh": "虛弱的",
    "emoji": "🤒",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really weak!"
  },
  {
    "word": "fast",
    "zh": "快速的",
    "emoji": "🚄",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really fast!"
  },
  {
    "word": "quick",
    "zh": "迅速的",
    "emoji": "⚡",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really quick!"
  },
  {
    "word": "slow",
    "zh": "慢的",
    "emoji": "🐢",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really slow!"
  },
  {
    "word": "early",
    "zh": "早的",
    "emoji": "🌅",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really early!"
  },
  {
    "word": "late",
    "zh": "晚的；遲到的",
    "emoji": "⏰",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really late!"
  },
  {
    "word": "new",
    "zh": "新的",
    "emoji": "🆕",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really new!"
  },
  {
    "word": "old",
    "zh": "舊的；老的",
    "emoji": "🕰️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really old!"
  },
  {
    "word": "young",
    "zh": "年輕的",
    "emoji": "🧑",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really young!"
  },
  {
    "word": "modern",
    "zh": "現代的",
    "emoji": "🏙️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really modern!"
  },
  {
    "word": "ancient",
    "zh": "古老的",
    "emoji": "🏛️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really ancient!"
  },
  {
    "word": "good",
    "zh": "好的",
    "emoji": "👍",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really good!"
  },
  {
    "word": "bad",
    "zh": "壞的",
    "emoji": "👎",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really bad!"
  },
  {
    "word": "great",
    "zh": "很棒的；偉大的",
    "emoji": "🌟",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really great!"
  },
  {
    "word": "wonderful",
    "zh": "美好的；絕妙的",
    "emoji": "✨",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really wonderful!"
  },
  {
    "word": "excellent",
    "zh": "優秀的",
    "emoji": "💯",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really excellent!"
  },
  {
    "word": "fantastic",
    "zh": "極好的；奇幻的",
    "emoji": "🎆",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really fantastic!"
  },
  {
    "word": "beautiful",
    "zh": "美麗的",
    "emoji": "🌺",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really beautiful!"
  },
  {
    "word": "pretty",
    "zh": "漂亮的",
    "emoji": "🌸",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really pretty!"
  },
  {
    "word": "handsome",
    "zh": "英俊的",
    "emoji": "😎",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really handsome!"
  },
  {
    "word": "cute",
    "zh": "可愛的",
    "emoji": "🐰",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really cute!"
  },
  {
    "word": "ugly",
    "zh": "醜陋的",
    "emoji": "👹",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really ugly!"
  },
  {
    "word": "smart",
    "zh": "聰明的",
    "emoji": "🧠",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really smart!"
  },
  {
    "word": "clever",
    "zh": "機靈的；聰明的",
    "emoji": "🦊",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really clever!"
  },
  {
    "word": "brave",
    "zh": "勇敢的",
    "emoji": "🦁",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really brave!"
  },
  {
    "word": "kind",
    "zh": "仁慈的；種類",
    "emoji": "💝",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really kind!"
  },
  {
    "word": "friendly",
    "zh": "友善的",
    "emoji": "🤝",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really friendly!"
  },
  {
    "word": "polite",
    "zh": "有禮貌的",
    "emoji": "🙇",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really polite!"
  },
  {
    "word": "honest",
    "zh": "誠實的",
    "emoji": "💎",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really honest!"
  },
  {
    "word": "lazy",
    "zh": "懶惰的",
    "emoji": "🦥",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really lazy!"
  },
  {
    "word": "shy",
    "zh": "害羞的",
    "emoji": "😳",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really shy!"
  },
  {
    "word": "funny",
    "zh": "有趣的；滑稽的",
    "emoji": "🤡",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really funny!"
  },
  {
    "word": "interesting",
    "zh": "有趣的",
    "emoji": "🤩",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really interesting!"
  },
  {
    "word": "boring",
    "zh": "無聊的",
    "emoji": "🥱",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really boring!"
  },
  {
    "word": "easy",
    "zh": "簡單的",
    "emoji": "👌",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really easy!"
  },
  {
    "word": "hard",
    "zh": "困難的；堅硬的",
    "emoji": "🪨",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really hard!"
  },
  {
    "word": "difficult",
    "zh": "困難的",
    "emoji": "🧩",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really difficult!"
  },
  {
    "word": "simple",
    "zh": "簡單的；樸素的",
    "emoji": "✨",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really simple!"
  },
  {
    "word": "important",
    "zh": "重要的",
    "emoji": "❗",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really important!"
  },
  {
    "word": "special",
    "zh": "特別的",
    "emoji": "🌟",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really special!"
  },
  {
    "word": "different",
    "zh": "不同的",
    "emoji": "🔀",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really different!"
  },
  {
    "word": "same",
    "zh": "相同的",
    "emoji": "🟰",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really same!"
  },
  {
    "word": "popular",
    "zh": "受歡迎的",
    "emoji": "🔥",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really popular!"
  },
  {
    "word": "famous",
    "zh": "著名的",
    "emoji": "🏆",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really famous!"
  },
  {
    "word": "safe",
    "zh": "安全的",
    "emoji": "🛡️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really safe!"
  },
  {
    "word": "dangerous",
    "zh": "危險的",
    "emoji": "⚠️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really dangerous!"
  },
  {
    "word": "careful",
    "zh": "小心的",
    "emoji": "👀",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really careful!"
  },
  {
    "word": "careless",
    "zh": "粗心的",
    "emoji": "🤦",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really careless!"
  },
  {
    "word": "comfortable",
    "zh": "舒適的",
    "emoji": "🛋️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really comfortable!"
  },
  {
    "word": "convenient",
    "zh": "方便的",
    "emoji": "🏪",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really convenient!"
  },
  {
    "word": "expensive",
    "zh": "昂貴的",
    "emoji": "💎",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really expensive!"
  },
  {
    "word": "cheap",
    "zh": "便宜的",
    "emoji": "🏷️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really cheap!"
  },
  {
    "word": "free",
    "zh": "免費的；自由的",
    "emoji": "🕊️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really free!"
  },
  {
    "word": "busy",
    "zh": "忙碌的",
    "emoji": "📋",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really busy!"
  },
  {
    "word": "quiet",
    "zh": "安靜的",
    "emoji": "🤫",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really quiet!"
  },
  {
    "word": "noisy",
    "zh": "吵鬧的",
    "emoji": "📢",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really noisy!"
  },
  {
    "word": "loud",
    "zh": "大聲的",
    "emoji": "🔊",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really loud!"
  },
  {
    "word": "dirty",
    "zh": "髒的",
    "emoji": "💩",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really dirty!"
  },
  {
    "word": "bright",
    "zh": "明亮的",
    "emoji": "💡",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really bright!"
  },
  {
    "word": "dark",
    "zh": "黑暗的",
    "emoji": "🌑",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really dark!"
  },
  {
    "word": "hot",
    "zh": "熱的",
    "emoji": "🥵",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really hot!"
  },
  {
    "word": "warm",
    "zh": "溫暖的",
    "emoji": "☀️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really warm!"
  },
  {
    "word": "cool",
    "zh": "涼爽的；酷的",
    "emoji": "😎",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really cool!"
  },
  {
    "word": "cold",
    "zh": "冷的",
    "emoji": "🥶",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 1,
    "sample": "This new storybook is really cold!"
  },
  {
    "word": "dry",
    "zh": "乾燥的",
    "emoji": "🏜️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really dry!"
  },
  {
    "word": "wet",
    "zh": "潮濕的",
    "emoji": "💧",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really wet!"
  },
  {
    "word": "sweet",
    "zh": "甜的",
    "emoji": "🍬",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really sweet!"
  },
  {
    "word": "sour",
    "zh": "酸的",
    "emoji": "🍋",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really sour!"
  },
  {
    "word": "salty",
    "zh": "鹹的",
    "emoji": "🧂",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really salty!"
  },
  {
    "word": "spicy",
    "zh": "辣的",
    "emoji": "🌶️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really spicy!"
  },
  {
    "word": "bitter",
    "zh": "苦的",
    "emoji": "☕",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really bitter!"
  },
  {
    "word": "delicious",
    "zh": "美味的",
    "emoji": "😋",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really delicious!"
  },
  {
    "word": "fresh",
    "zh": "新鮮的",
    "emoji": "🥬",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really fresh!"
  },
  {
    "word": "round",
    "zh": "圓形的",
    "emoji": "⭕",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really round!"
  },
  {
    "word": "square",
    "zh": "正方形的；廣場",
    "emoji": "🟦",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really square!"
  },
  {
    "word": "straight",
    "zh": "筆直的",
    "emoji": "⬆️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 3,
    "sample": "This new storybook is really straight!"
  },
  {
    "word": "empty",
    "zh": "空的",
    "emoji": "🫙",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really empty!"
  },
  {
    "word": "ready",
    "zh": "準備好的",
    "emoji": "✅",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really ready!"
  },
  {
    "word": "sure",
    "zh": "確定的",
    "emoji": "👍",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really sure!"
  },
  {
    "word": "true",
    "zh": "真實的",
    "emoji": "✔️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really true!"
  },
  {
    "word": "wrong",
    "zh": "錯誤的",
    "emoji": "❌",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really wrong!"
  },
  {
    "word": "right",
    "zh": "正確的；右邊",
    "emoji": "➡️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really right!"
  },
  {
    "word": "left",
    "zh": "左邊",
    "emoji": "⬅️",
    "pos": "adj.",
    "cat": "adjectives",
    "level": 2,
    "sample": "This new storybook is really left!"
  },
  {
    "word": "always",
    "zh": "總是",
    "emoji": "♾️",
    "pos": "adv.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"always\" in a sentence."
  },
  {
    "word": "usually",
    "zh": "通常",
    "emoji": "🔁",
    "pos": "adv.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"usually\" in a sentence."
  },
  {
    "word": "often",
    "zh": "經常",
    "emoji": "🔄",
    "pos": "adv.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"often\" in a sentence."
  },
  {
    "word": "sometimes",
    "zh": "有時候",
    "emoji": "🌤️",
    "pos": "adv.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"sometimes\" in a sentence."
  },
  {
    "word": "seldom",
    "zh": "很少",
    "emoji": "📉",
    "pos": "adv.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"seldom\" in a sentence."
  },
  {
    "word": "never",
    "zh": "從不",
    "emoji": "🚫",
    "pos": "adv.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"never\" in a sentence."
  },
  {
    "word": "already",
    "zh": "已經",
    "emoji": "✅",
    "pos": "adv.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"already\" in a sentence."
  },
  {
    "word": "almost",
    "zh": "幾乎",
    "emoji": "🎯",
    "pos": "adv.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"almost\" in a sentence."
  },
  {
    "word": "together",
    "zh": "一起",
    "emoji": "🤝",
    "pos": "adv.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"together\" in a sentence."
  },
  {
    "word": "again",
    "zh": "再次",
    "emoji": "🔁",
    "pos": "adv.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"again\" in a sentence."
  },
  {
    "word": "soon",
    "zh": "很快；不久",
    "emoji": "⏩",
    "pos": "adv.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"soon\" in a sentence."
  },
  {
    "word": "still",
    "zh": "仍然",
    "emoji": "⏳",
    "pos": "adv.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"still\" in a sentence."
  },
  {
    "word": "really",
    "zh": "真正地",
    "emoji": "❗",
    "pos": "adv.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"really\" in a sentence."
  },
  {
    "word": "very",
    "zh": "非常",
    "emoji": "💯",
    "pos": "adv.",
    "cat": "grammar",
    "level": 1,
    "sample": "Try using the word \"very\" in a sentence."
  },
  {
    "word": "maybe",
    "zh": "也許；可能",
    "emoji": "🤷",
    "pos": "adv.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"maybe\" in a sentence."
  },
  {
    "word": "perhaps",
    "zh": "或許",
    "emoji": "🤔",
    "pos": "adv.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"perhaps\" in a sentence."
  },
  {
    "word": "however",
    "zh": "然而",
    "emoji": "↩️",
    "pos": "adv.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"however\" in a sentence."
  },
  {
    "word": "therefore",
    "zh": "因此",
    "emoji": "➡️",
    "pos": "adv.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"therefore\" in a sentence."
  },
  {
    "word": "because",
    "zh": "因為",
    "emoji": "💡",
    "pos": "conj.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"because\" in a sentence."
  },
  {
    "word": "although",
    "zh": "雖然",
    "emoji": "⚖️",
    "pos": "conj.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"although\" in a sentence."
  },
  {
    "word": "before",
    "zh": "在……之前",
    "emoji": "⏮️",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"before\" in a sentence."
  },
  {
    "word": "after",
    "zh": "在……之後",
    "emoji": "⏭️",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"after\" in a sentence."
  },
  {
    "word": "during",
    "zh": "在……期間",
    "emoji": "⏳",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"during\" in a sentence."
  },
  {
    "word": "until",
    "zh": "直到……為止",
    "emoji": "🛑",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"until\" in a sentence."
  },
  {
    "word": "between",
    "zh": "在兩者之間",
    "emoji": "↔️",
    "pos": "prep.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"between\" in a sentence."
  },
  {
    "word": "among",
    "zh": "在三者以上之中",
    "emoji": "👥",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"among\" in a sentence."
  },
  {
    "word": "behind",
    "zh": "在……後面",
    "emoji": "⬅️",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"behind\" in a sentence."
  },
  {
    "word": "beside",
    "zh": "在……旁邊",
    "emoji": "➡️",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"beside\" in a sentence."
  },
  {
    "word": "under",
    "zh": "在……下面",
    "emoji": "⬇️",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"under\" in a sentence."
  },
  {
    "word": "above",
    "zh": "在……上方",
    "emoji": "⬆️",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"above\" in a sentence."
  },
  {
    "word": "below",
    "zh": "在……下方",
    "emoji": "⬇️",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"below\" in a sentence."
  },
  {
    "word": "inside",
    "zh": "在……裡面",
    "emoji": "📥",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"inside\" in a sentence."
  },
  {
    "word": "outside",
    "zh": "在……外面",
    "emoji": "📤",
    "pos": "prep.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"outside\" in a sentence."
  },
  {
    "word": "around",
    "zh": "在……周圍；大約",
    "emoji": "🔄",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"around\" in a sentence."
  },
  {
    "word": "through",
    "zh": "穿過；通過",
    "emoji": "🚇",
    "pos": "prep.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"through\" in a sentence."
  },
  {
    "word": "across",
    "zh": "橫越；在對面",
    "emoji": "🌉",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"across\" in a sentence."
  },
  {
    "word": "along",
    "zh": "沿著",
    "emoji": "🛣️",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"along\" in a sentence."
  },
  {
    "word": "toward",
    "zh": "朝向",
    "emoji": "🎯",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"toward\" in a sentence."
  },
  {
    "word": "without",
    "zh": "沒有；缺乏",
    "emoji": "🚫",
    "pos": "prep.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"without\" in a sentence."
  },
  {
    "word": "about",
    "zh": "關於；大約",
    "emoji": "💬",
    "pos": "prep.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"about\" in a sentence."
  },
  {
    "word": "everyone",
    "zh": "每個人",
    "emoji": "👥",
    "pos": "pron.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"everyone\" in a sentence."
  },
  {
    "word": "everything",
    "zh": "每件事；一切",
    "emoji": "🌟",
    "pos": "pron.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"everything\" in a sentence."
  },
  {
    "word": "someone",
    "zh": "某人",
    "emoji": "👤",
    "pos": "pron.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"someone\" in a sentence."
  },
  {
    "word": "something",
    "zh": "某物；某事",
    "emoji": "📦",
    "pos": "pron.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"something\" in a sentence."
  },
  {
    "word": "nothing",
    "zh": "沒有任何事",
    "emoji": "⭕",
    "pos": "pron.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"nothing\" in a sentence."
  },
  {
    "word": "somewhere",
    "zh": "在某處",
    "emoji": "📍",
    "pos": "adv.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"somewhere\" in a sentence."
  },
  {
    "word": "everywhere",
    "zh": "到處",
    "emoji": "🌍",
    "pos": "adv.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"everywhere\" in a sentence."
  },
  {
    "word": "enough",
    "zh": "足夠的",
    "emoji": "👌",
    "pos": "adj.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"enough\" in a sentence."
  },
  {
    "word": "several",
    "zh": "幾個的；數個",
    "emoji": "🔢",
    "pos": "adj.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"several\" in a sentence."
  },
  {
    "word": "another",
    "zh": "另一個",
    "emoji": "➕",
    "pos": "adj.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"another\" in a sentence."
  },
  {
    "word": "please",
    "zh": "請",
    "emoji": "🙏",
    "pos": "interj.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"please\" in a sentence."
  },
  {
    "word": "sorry",
    "zh": "對不起",
    "emoji": "🙇",
    "pos": "adj.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"sorry\" in a sentence."
  },
  {
    "word": "welcome",
    "zh": "歡迎",
    "emoji": "🤗",
    "pos": "interj.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"welcome\" in a sentence."
  },
  {
    "word": "excuse",
    "zh": "原諒；藉口",
    "emoji": "🙋",
    "pos": "v.",
    "cat": "grammar",
    "level": 2,
    "sample": "Try using the word \"excuse\" in a sentence."
  },
  {
    "word": "congratulations",
    "zh": "恭喜；祝賀",
    "emoji": "🎉",
    "pos": "n.",
    "cat": "grammar",
    "level": 3,
    "sample": "Try using the word \"congratulations\" in a sentence."
  }
];
