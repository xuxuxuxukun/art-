"""
English Drama Theater - 英语口语小剧场扮演网页
用于课堂英语口语练习的互动应用
"""

import streamlit as st
import re
from io import StringIO

# ==================== 剧本数据 ====================

SCRIPTS = {
    "The \"Deep\" Meaning": {
        "theme": "艺术评论",
        "setting": "A modern art gallery. A prestigious art critic, HELEN, wearing oversized glasses and an expensive scarf, is standing before an abstract painting. JIM, a humble janitor with a mop and bucket, is nearby, looking at the same painting.",
        "characters": {
            "HELEN": {
                "name": "HELEN",
                "description": "A snobbish art critic with an inflated sense of her own expertise",
                "personality": "Pretentious, dramatic, speaks in riddles"
            },
            "JIM": {
                "name": "JIM", 
                "description": "A friendly janitor who speaks plainly and honestly",
                "personality": "Genuine, down-to-earth, curious"
            }
        },
        "scenes": [
            {
                "scene_num": 1,
                "title": "Scene 1: The Encounter",
                "dialogue": [
                    {
                        "speaker": "HELEN",
                        "line": "Ah, the profound dichotomy of form and void! This piece speaks to the existential crisis of our generation.",
                        "acting_tip": "Cup your hand to your chin, nod sagely, and speak as if revealing ancient wisdom. Use a dramatic, theatrical tone.",
                        "vocab": {
                            "dichotomy": {"pron": "/daɪˈkɒtəmi/", "meaning": "二分法，对立", "note": "指两个对立或对比的概念"},
                            "form and void": {"pron": "/fɔːm ænd vɔɪd/", "meaning": "形式与虚空", "note": "艺术术语，探讨实体与空间的关系"},
                            "existential crisis": {"pron": "/ˌɛɡzɪˈstɛnʃəl ˈkraɪsɪs/", "meaning": "存在危机", "note": "对生命意义的深刻焦虑"}
                        }
                    },
                    {
                        "speaker": "JIM",
                        "line": "Uh... it's a red blob on a white canvas. I spilled some paint here yesterday. Did they frame it?",
                        "acting_tip": "Lean on your mop, tilt your head in confusion, scratch your head. Speak in a casual, folksy tone.",
                        "vocab": {
                            "blob": {"pron": "/blɒb/", "meaning": "一团，斑点", "note": "形状不规则的物体"},
                            "spilled": {"pron": "/spɪld/", "meaning": "洒出，溢出", "note": "spill的过去式"},
                            "frame": {"pron": "/freɪm/", "meaning": "装框", "note": "给画作加上边框"}
                        }
                    },
                    {
                        "speaker": "HELEN",
                        "line": "Your inability to perceive the metaphysical layers reveals your... limited aesthetic vocabulary.",
                        "acting_tip": "Adjust glasses, look down nose disapprovingly. Sigh heavily as if disappointed by lesser minds.",
                        "vocab": {
                            "inability": {"pron": "/ˌɪnəˈbɪləti/", "meaning": "无能力，无法", "note": "lack of ability"},
                            "perceive": {"pron": "/pəˈsiːv/", "meaning": "感知，理解", "note": "to see or understand"},
                            "metaphysical": {"pron": "/ˌmɛtəˈfɪzɪkəl/", "meaning": "形而上学的，超自然的", "note": "超越物质世界的概念"},
                            "aesthetic": {"pron": "/iːsˈθɛtɪk/", "meaning": "美学的，审美的", "note": "与美和艺术相关的"}
                        }
                    },
                    {
                        "speaker": "JIM",
                        "line": "I clean the toilets and sweep the floors. But I can see that red is red and white is white.",
                        "acting_tip": "Shrug shoulders, spread hands open honestly. Speak simply without pretense.",
                        "vocab": {
                            "toilets": {"pron": "/ˈtɔɪlɪts/", "meaning": "厕所", "note": "restrooms"},
                            "sweep": {"pron": "/swiːp/", "meaning": "扫地", "note": "to clean the floor with a broom"}
                        }
                    }
                ]
            },
            {
                "scene_num": 2,
                "title": "Scene 2: The Challenge",
                "dialogue": [
                    {
                        "speaker": "HELEN",
                        "line": "The crimson represents the blood of artistic passion! The white, the purity of unblemished vision!",
                        "acting_tip": "Gesture wildly to the painting, eyes wide with feigned inspiration. Make grand sweeping arm movements.",
                        "vocab": {
                            "crimson": {"pron": "/ˈkrɪmzən/", "meaning": "深红色", "note": "a deep red color"},
                            "passion": {"pron": "/ˈpæʃən/", "meaning": "激情，热烈", "note": "strong emotion"},
                            "unblemished": {"pron": "/ʌnˈblɛmɪʃt/", "meaning": "无瑕疵的，完美的", "note": "perfect, without any flaws"}
                        }
                    },
                    {
                        "speaker": "JIM",
                        "line": "It's ketchup and mayo mixed together. I had a hotdog for lunch.",
                        "acting_tip": "Laugh good-naturedly, tap the mop handle. Show genuine amusement at the absurdity.",
                        "vocab": {
                            "ketchup": {"pron": "/ˈkɛtʃəp/", "meaning": "番茄酱", "note": "tomato sauce"},
                            "mayo": {"pron": "/ˈmeɪoʊ/", "meaning": "蛋黄酱", "note": "mayonnaise的缩写"},
                            "hotdog": {"pron": "/ˈhɒtˌdɒɡ/", "meaning": "热狗", "note": "一种快餐食物"}
                        }
                    },
                    {
                        "speaker": "HELEN",
                        "line": "You... you philistine! Art is not about literal interpretation! It's about FEELING!",
                        "acting_tip": "Clutch chest dramatically, step back in shock. Raise voice with righteous indignation.",
                        "vocab": {
                            "philistine": {"pron": "/ˈfɪlɪstaɪn/", "meaning": "庸人，审美粗俗者", "note": "a person who does not appreciate art or culture"},
                            "literal": {"pron": "/ˈlɪtərəl/", "meaning": "字面的", "note": "exact meaning, not symbolic"},
                            "interpretation": {"pron": "/ɪnˌtɜːprɪˈteɪʃən/", "meaning": "解读，诠释", "note": "explanation or meaning"}
                        }
                    },
                    {
                        "speaker": "JIM",
                        "line": "I feel like you need to get out more. You should visit my cousin's farm. Real art is a cow.",
                        "acting_tip": "Cross arms, nod knowingly as if giving good advice. Speak like a wise old sage.",
                        "vocab": {
                            "get out more": {"pron": "/ɡɛt aʊt ˈmɔː/", "meaning": "多出去走走", "note": "习语，暗示某人脱离实际"},
                            "philosopher": {"pron": "/fɪˈlɒsəfə/", "meaning": "哲学家", "note": "虽然未用，但Jim像在扮演一个"}
                        }
                    }
                ]
            },
            {
                "scene_num": 3,
                "title": "Scene 3: The Twist",
                "dialogue": [
                    {
                        "speaker": "HELEN",
                        "line": "This painting... this masterpiece... it has made me question everything I thought I knew!",
                        "acting_tip": "Sit down slowly on the gallery bench, head in hands. Voice becomes quieter, genuinely confused.",
                        "vocab": {
                            "masterpiece": {"pron": "/ˈmɑːstəpiːs/", "meaning": "杰作", "note": "a work of outstanding artistry"},
                            "question": {"pron": "/ˈkwɛstʃən/", "meaning": "质疑", "note": "to doubt or challenge"}
                        }
                    },
                    {
                        "speaker": "JIM",
                        "line": "That happens to me too. Every time I look at the microwave display.",
                        "acting_tip": "Sit beside her comfortingly, pat her shoulder gently. Show kind concern in your voice.",
                        "vocab": {
                            "microwave": {"pron": "/ˈmaɪkrəweɪv/", "meaning": "微波炉", "note": "kitchen appliance"},
                            "display": {"pron": "/dɪˈspleɪ/", "meaning": "显示", "note": "screen or show"}
                        }
                    },
                    {
                        "speaker": "HELEN",
                        "line": "You've taught me something today, Jim. Perhaps art is simpler than we pretend.",
                        "acting_tip": "Look up with dawning realization, smile genuinely. Remove fancy glasses to see more clearly.",
                        "vocab": {
                            "taught": {"pron": "/tɔːt/", "meaning": "教会", "note": "teach的过去式"},
                            "dawning": {"pron": "/ˈdɔːnɪŋ/", "meaning": "开始明白", "note": "beginning to understand"},
                            "realization": {"pron": "/ˌrɪəlaɪˈzeɪʃən/", "meaning": "认识，领悟", "note": "the moment of understanding"}
                        }
                    },
                    {
                        "speaker": "JIM",
                        "line": "I didn't teach you anything. I just mop the floors. But... would you like some coffee?",
                        "acting_tip": "Stand up, pick up mop and bucket, offer hand warmly. Simple kindness should shine through.",
                        "vocab": {
                            "mop": {"pron": "/mɒp/", "meaning": "拖把", "note": "cleaning tool for floors"}
                        }
                    }
                ]
            }
        ]
    },
    
    "The Invisible Masterpiece": {
        "theme": "童话新编",
        "setting": "A royal palace throne room. KING ALBERT is seated on an ornate throne, wearing his magnificent crown. COURT ARTIST MARIA is nervously clutching her paintbrushes. The kingdom's most famous TAILOR, CESAR, stands proudly with his assistant PIA.",
        "characters": {
            "ALBERT": {
                "name": "KING ALBERT",
                "description": "A king who values appearing intelligent and wise above all else",
                "personality": "Vanity-driven, easily influenced by flattery"
            },
            "MARIA": {
                "name": "MARIA",
                "description": "The royal artist who values truth and honesty",
                "personality": "Brave, honest, speaks her mind"
            }
        },
        "scenes": [
            {
                "scene_num": 1,
                "title": "Scene 1: The Royal Decree",
                "dialogue": [
                    {
                        "speaker": "ALBERT",
                        "line": "I am the wisest ruler in all the land! Therefore, I shall commission the finest tapestry in existence!",
                        "acting_tip": "Stand tall, puff out chest, gesture grandly with scepter. Speak in booming royal voice.",
                        "vocab": {
                            "wisest": {"pron": "/ˈwaɪzɪst/", "meaning": "最明智的", "note": "wise的最高级"},
                            "commission": {"pron": "/kəˈmɪʃən/", "meaning": "委托制作", "note": "to officially ask someone to create something"},
                            "tapestry": {"pron": "/ˈtæpɪstri/", "meaning": "挂毯，织锦", "note": "decorative cloth art"},
                            "in existence": {"pron": "/ɪn ɪɡˈzɪstəns/", "meaning": "存在的", "note": "习语短语"}
                        }
                    },
                    {
                        "speaker": "MARIA",
                        "line": "Your Majesty, I am the royal artist. Should I not be creating this grand work?",
                        "acting_tip": "Step forward with paintbrush in hand, bow respectfully, speak with quiet confidence.",
                        "vocab": {
                            "Majesty": {"pron": "/ˈmædʒɪsti/", "meaning": "陛下", "note": "title for a king or queen"},
                            "royal": {"pron": "/ˈrɔɪəl/", "meaning": "皇家的", "note": "belonging to the king/queen"},
                            "grand": {"pron": "/ɡrænd/", "meaning": "宏大的，壮观的", "note": "impressive, magnificent"}
                        }
                    },
                    {
                        "speaker": "ALBERT",
                        "line": "Ah, but the famous Cesar from the Eastern Kingdoms has arrived! His reputation precedes him!",
                        "acting_tip": "Wave dismissively at Maria, then gesture excitedly toward Cesar. Show favoritism.",
                        "vocab": {
                            "reputation": {"pron": "/ˌrɛpjʊˈteɪʃən/", "meaning": "名声，声誉", "note": "what people think of someone"},
                            "precedes": {"pron": "/prɪˈsiːdz/", "meaning": "先于，在...之前", "note": "to come before"}
                        }
                    },
                    {
                        "speaker": "CESAR",
                        "line": "I weave cloth so magnificent, so breathtaking, that only the wisest can perceive its beauty!",
                        "acting_tip": "Bow deeply with hand over heart, smile mysteriously. Speak with theatrical confidence.",
                        "vocab": {
                            "weave": {"pron": "/wiːv/", "meaning": "编织", "note": "to make cloth"},
                            "breathtaking": {"pron": "/ˈbrɛθˌteɪkɪŋ/", "meaning": "令人惊叹的", "note": "extremely amazing"},
                            "perceive": {"pron": "/pəˈsiːv/", "meaning": "感知，领会", "note": "to see or understand"}
                        }
                    }
                ]
            },
            {
                "scene_num": 2,
                "title": "Scene 2: The Invisible Fabric",
                "dialogue": [
                    {
                        "speaker": "ALBERT",
                        "line": "Marvellous! But wait... I see nothing! The cloth... it appears to be invisible!",
                        "acting_tip": "Rub eyes dramatically, lean forward squinting, then break into nervous laughter.",
                        "vocab": {
                            "marvellous": {"pron": "/ˈmɑːvələs/", "meaning": "极好的（英式）", "note": "marvelous的美式拼写"},
                            "invisible": {"pron": "/ɪnˈvɪzɪbəl/", "meaning": "看不见的", "note": "that cannot be seen"},
                            "appears": {"pron": "/əˈpɪəz/", "meaning": "似乎，看起来", "note": "seems, looks like"}
                        }
                    },
                    {
                        "speaker": "CESAR",
                        "line": "Precisely, Your Majesty! You are indeed wise! The fabric is invisible to those who are foolish!",
                        "acting_tip": "Smile cunningly, bow again, gesture at empty loom. Maintain mysterious confidence.",
                        "vocab": {
                            "precisely": {"pron": "/prɪˈsaɪsli/", "meaning": "正是如此", "note": "exactly, that's right"},
                            "foolish": {"pron": "/ˈfuːlɪʃ/", "meaning": "愚蠢的", "note": "not smart, silly"}
                        }
                    },
                    {
                        "speaker": "ALBERT",
                        "line": "I am wise! Of course I am wise! The most wisest of all! Fashion me this invisible robe immediately!",
                        "acting_tip": "Clap hands together excitedly, nod vigorously, pride overwhelming any doubt.",
                        "vocab": {
                            "fashion": {"pron": "/ˈfæʃən/", "meaning": "制作", "note": "to make or shape"},
                            "robe": {"pron": "/roʊb/", "meaning": "长袍", "note": "long garment worn by royalty"},
                            "immediately": {"pron": "/ɪˈmiːdiətli/", "meaning": "立刻，马上", "note": "right now, at once"}
                        }
                    },
                    {
                        "speaker": "MARIA",
                        "line": "Forgive me, Your Majesty, but I must speak honestly. There is no fabric. I see nothing at all.",
                        "acting_tip": "Take deep breath, step forward firmly, clasp hands together. Nervous but determined.",
                        "vocab": {
                            "forgive": {"pron": "/fəˈɡɪv/", "meaning": "原谅", "note": "to excuse someone"},
                            "honestly": {"pron": "/ˈɒnɪstli/", "meaning": "诚实地说", "note": "speaking truth"},
                            "at all": {"pron": "/æt ɔːl/", "meaning": "完全，根本", "note": "强调否定"}
                        }
                    }
                ]
            },
            {
                "scene_num": 3,
                "title": "Scene 3: The Truth",
                "dialogue": [
                    {
                        "speaker": "ALBERT",
                        "line": "Silence! Are you calling ME a fool?! Guards! Remove this insulting artist from my sight!",
                        "acting_tip": "Stand abruptly, face turning red, point accusingly. Royal authority being challenged.",
                        "vocab": {
                            "silence": {"pron": "/ˈsaɪləns/", "meaning": "安静", "note": "be quiet"},
                            "insulting": {"pron": "/ɪnˈsʌltɪŋ/", "meaning": "侮辱的", "note": "offending, disrespectful"},
                            "sight": {"pron": "/saɪt/", "meaning": "视线", "note": "where you can see"}
                        }
                    },
                    {
                        "speaker": "MARIA",
                        "line": "I would rather be exiled in truth than remain silent in deception. Your Majesty, please listen!",
                        "acting_tip": "Drop to knees pleading, hands clasped, eyes pleading. Show genuine loyalty.",
                        "vocab": {
                            "exiled": {"pron": "/ˈɛɡzaɪld/", "meaning": "流放的", "note": "forced to leave one's country"},
                            "deception": {"pron": "/dɪˈsɛpʃən/", "meaning": "欺骗", "note": "lying, fraud"},
                            "remain": {"pron": "/rɪˈmeɪn/", "meaning": "保持，继续", "note": "to stay"}
                        }
                    },
                    {
                        "speaker": "CESAR",
                        "line": "She is jealous of my superior talent! Your Majesty, this common artist mocks your greatness!",
                        "acting_tip": "Step behind the King, whisper conspiratorially, gesture dramatically at Maria.",
                        "vocab": {
                            "jealous": {"pron": "/ˈdʒɛləs/", "meaning": "嫉妒的", "note": "envious of others"},
                            "superior": {"pron": "/suːˈpɪəriə/", "meaning": " superior", "note": "better, of higher quality"},
                            "mocks": {"pron": "/mɒks/", "meaning": "嘲笑", "note": "to ridicule or make fun of"},
                            "greatness": {"pron": "/ˈɡreɪtnəs/", "meaning": "伟大", "note": "being great"}
                        }
                    },
                    {
                        "speaker": "ALBERT",
                        "line": "The tailor speaks wisdom! Now Maria, tell me... can you NOT see the fabric? Say it!",
                        "acting_tip": "Step closer threateningly, looming over Maria. Demand she admit 'fault'.",
                        "vocab": {
                            "wisdom": {"pron": "/ˈwɪzdəm/", "meaning": "智慧", "note": "knowledge and good judgment"},
                            "threateningly": {"pron": "/ˈθrɛtənɪŋli/", "meaning": "威胁地", "note": "in a threatening way"},
                            "looming": {"pron": "/ˈluːmɪŋ/", "meaning": "逼近的", "note": "appearing large and threatening"}
                        }
                    },
                    {
                        "speaker": "MARIA",
                        "line": "I see... empty looms. Nothing more. But I also see a King brave enough to hear the truth.",
                        "acting_tip": "Stand tall despite fear, meet King's eyes, speak with quiet dignity and respect.",
                        "vocab": {
                            "empty": {"pron": "/ˈɛmpti/", "meaning": "空的", "note": "with nothing inside"},
                            "looms": {"pron": "/luːmz/", "meaning": "织布机", "note": "weaving machines"},
                            "brave": {"pron": "/breɪv/", "meaning": "勇敢的", "note": "not afraid"},
                            "dignity": {"pron": "/ˈdɪɡnɪti/", "meaning": "尊严", "note": "respect and self-respect"}
                        }
                    }
                ]
            },
            {
                "scene_num": 4,
                "title": "Scene 4: The Royal Parade",
                "dialogue": [
                    {
                        "speaker": "ALBERT",
                        "line": "Fine! I shall wear this magnificent invisible robe to the grand parade tomorrow! All shall see!",
                        "acting_tip": "Throw arms wide triumphantly, laugh grandly. Decide to double down on the lie.",
                        "vocab": {
                            "triumphantly": {"pron": "/traɪˈʌmfəntli/", "meaning": "胜利地", "note": "in a victorious way"},
                            "parade": {"pron": "/pəˈreɪd/", "meaning": "游行", "note": "public procession"},
                            "magnificent": {"pron": "/mæɡˈnɪfɪsənt/", "meaning": "壮丽的", "note": "extremely beautiful"}
                        }
                    },
                    {
                        "speaker": "MARIA",
                        "line": "Then I shall march behind you, Your Majesty. Not to mock you, but to protect you.",
                        "acting_tip": "Step forward gently, offer kind smile. Show protective loyalty despite rejection.",
                        "vocab": {
                            "march": {"pron": "/mɑːtʃ/", "meaning": "行进，游行", "note": "to walk in a procession"},
                            "protect": {"pron": "/prəˈtɛkt/", "meaning": "保护", "note": "to keep safe"}
                        }
                    },
                    {
                        "speaker": "ALBERT",
                        "line": "Very well! Let us teach this kingdom what wisdom looks like! Now... where is my crown?",
                        "acting_tip": "Gesture expansively, then pat head confusedly, realize crown is missing. Comedic timing!",
                        "vocab": {
                            "expandively": {"pron": "/ɪkˈspænsɪvli/", "meaning": "广阔地", "note": "in a wide-ranging way"},
                            "confusedly": {"pron": "/kənˈfjuːzdɪli/", "meaning": "困惑地", "note": "in a puzzled way"},
                            "comedic": {"pron": "/kəˈmiːdɪk/", "meaning": "喜剧的", "note": "funny, humorous"}
                        }
                    },
                    {
                        "speaker": "MARIA",
                        "line": "Cesar has it, Your Majesty. Along with your golden belt. He needed 'samples' for the design.",
                        "acting_tip": "Raise eyebrow knowingly, arms crossed, glance at Cesar. Point out the obvious scam.",
                        "vocab": {
                            "samples": {"pron": "/ˈsæmpəlz/", "meaning": "样品", "note": "examples for testing"},
                            "design": {"pron": "/dɪˈzaɪn/", "meaning": "设计", "note": "plan or pattern"}
                        }
                    },
                    {
                        "speaker": "CESAR",
                        "line": "I... uh... must return to my workshop! The fabric! It weaves itself! Goodbye forever!",
                        "acting_tip": "Grab PIA's hand, bow mockingly, then run offstage quickly. Caught in the act!",
                        "vocab": {
                            "workshop": {"pron": "/ˈwɜːkʃɒp/", "meaning": "工作室", "note": "workplace"},
                            "forever": {"pron": "/fəˈrɛvə/", "meaning": "永远", "note": "for all time"}
                        }
                    }
                ]
            }
        ]
    },
    
    "The Abstract Portrait": {
        "theme": "艺术与生活",
        "setting": "A messy artist's studio. Paint is everywhere. EMMA, an established art gallery owner in an elegant black dress, examines a chaotic canvas. ZACK, a young painter covered in paint stains, watches nervously from across the room.",
        "characters": {
            "EMMA": {
                "name": "EMMA",
                "description": "A sophisticated gallery owner who only values traditional, 'serious' art",
                "personality": "Professional, judgmental, eventually surprised"
            },
            "ZACK": {
                "name": "ZACK",
                "name_cn": "扎克",
                "description": "A passionate young painter whose art is unconventional but genuine",
                "personality": "Nervous, authentic, creative"
            }
        },
        "scenes": [
            {
                "scene_num": 1,
                "title": "Scene 1: The Gallery Visit",
                "dialogue": [
                    {
                        "speaker": "EMMA",
                        "line": "Zack, I've reviewed your portfolio. The brushwork is... unconventional. The composition is... chaotic.",
                        "acting_tip": "Flip through papers disapprovingly, remove glasses to clean them. Speak in measured, professional tones.",
                        "vocab": {
                            "portfolio": {"pron": "/pɔːtˈfoʊlioʊ/", "meaning": "作品集", "note": "collection of work samples"},
                            "brushwork": {"pron": "/ˈbrʌʃwɜːrk/", "meaning": "笔触", "note": "way paint is applied"},
                            "unconventional": {"pron": "/ˌʌnkənˈvɛnʃənəl/", "meaning": "非传统的", "note": "not following normal rules"},
                            "composition": {"pron": "/ˌkɒmpəˈzɪʃən/", "meaning": "构图", "note": "arrangement of elements in art"},
                            "chaotic": {"pron": "/keɪˈɒtɪk/", "meaning": "混乱的", "note": "completely disorganized"}
                        }
                    },
                    {
                        "speaker": "ZACK",
                        "line": "You said to paint from my heart! So I painted my morning routine. The struggle, the coffee, the cat!",
                        "acting_tip": "Gesture excitedly to various messy canvases, hands covered in paint, speak with defensive enthusiasm.",
                        "vocab": {
                            "from my heart": {"pron": "/frɒm maɪ hɑːt/", "meaning": "发自内心", "note": "习语，真诚地"},
                            "routine": {"pron": "/ruːˈtiːn/", "meaning": "日常", "note": "daily activities"},
                            "struggle": {"pron": "/ˈstrʌɡəl/", "meaning": "挣扎", "note": "difficult effort"}
                        }
                    },
                    {
                        "speaker": "EMMA",
                        "line": "Where is the subject? Where is the technique? This is not art. This is... this is a disaster!",
                        "acting_tip": "Hold up a particularly wild painting, gasp dramatically, cover eyes with hand.",
                        "vocab": {
                            "subject": {"pron": "/ˈsʌbdʒɪkt/", "meaning": "主题，主角", "note": "main topic or person in art"},
                            "technique": {"pron": "/tɛkˈniːk/", "meaning": "技法", "note": "method or skill"},
                            "disaster": {"pron": "/dɪˈzæstə/", "meaning": "灾难", "note": "complete failure"}
                        }
                    },
                    {
                        "speaker": "ZACK",
                        "line": "My cat Mr. Whiskers IS the subject! And the technique is called 'existential splatterism'!",
                        "acting_tip": "Point proudly at a painting of an orange blob that might be a cat. Chin up with mock pride.",
                        "vocab": {
                            "existential": {"pron": "/ˌɛɡzɪˈstɛnʃəl/", "meaning": "存在的", "note": "related to existence"},
                            "splatterism": {"pron": "/ˈsplætərɪzəm/", "meaning": "飞溅主义", "note": "made-up art movement name"}
                        }
                    }
                ]
            },
            {
                "scene_num": 2,
                "title": "Scene 2: The Accusation",
                "dialogue": [
                    {
                        "speaker": "EMMA",
                        "line": "I've shown Picasso's cubism, Monet's impressionism, and Warhol's pop art. But THIS is beyond me!",
                        "acting_tip": "Gesture around the studio helplessly, shrug shoulders. Genuinely confused by what she sees.",
                        "vocab": {
                            "cubism": {"pron": "/ˈkjuːbɪzəm/", "meaning": "立体主义", "note": "art movement with geometric shapes"},
                            "impressionism": {"pron": "/ɪmˈprɛʃənɪzəm/", "meaning": "印象派", "note": "art focused on light and color"},
                            "pop art": {"pron": "/pɒp ɑːt/", "meaning": "波普艺术", "note": "art using popular culture images"},
                            "beyond me": {"pron": "/bɪˈjɒnd miː/", "meaning": "我无法理解", "note": "习语，超出理解范围"}
                        }
                    },
                    {
                        "speaker": "ZACK",
                        "line": "Maybe that's the problem. Art got too serious. My art is about feeling, not perfection.",
                        "acting_tip": "Sit down on paint-stained stool, speak softly but firmly. Show quiet conviction.",
                        "vocab": {
                            "serious": {"pron": "/ˈsɪəriəs/", "meaning": "严肃的", "note": "not joking, important"},
                            "perfection": {"pron": "/pəˈfɛkʃən/", "meaning": "完美", "note": "being completely flawless"}
                        }
                    },
                    {
                        "speaker": "EMMA",
                        "line": "Feeling? Art is a profession! It requires training, discipline, mastery of fundamentals!",
                        "acting_tip": "Stand firm, hands on hips, lecture mode activated. Defense of traditional values.",
                        "vocab": {
                            "profession": {"pron": "/prəˈfɛʃən/", "meaning": "职业", "note": "paid occupation"},
                            "discipline": {"pron": "/ˈdɪsɪplɪn/", "meaning": "纪律，训练", "note": "strict control and training"},
                            "mastery": {"pron": "/ˈmæstəri/", "meaning": "精通", "note": "complete skill"},
                            "fundamentals": {"pron": "/ˌfʌndəˈmɛntəlz/", "meaning": "基础知识", "note": "basic principles"}
                        }
                    },
                    {
                        "speaker": "ZACK",
                        "line": "Mastery of fundamentals? My fundamentals are breakfast, video games, and existential dread!",
                        "acting_tip": "Count on paint-covered fingers, then slump dramatically. Gen-Z artist energy.",
                        "vocab": {
                            "dread": {"pron": "/drɛd/", "meaning": "恐惧，焦虑", "note": "great fear about something"},
                            "gen-z": {"pron": "/dʒiːn ˈziː/", "meaning": "Z世代", "note": "Generation Z, born 1997-2012"}
                        }
                    }
                ]
            },
            {
                "scene_num": 3,
                "title": "Scene 3: The Discovery",
                "dialogue": [
                    {
                        "speaker": "EMMA",
                        "line": "Fine! Show me your 'masterpiece'. The one you've been working on for months. Prove yourself!",
                        "acting_tip": "Cross arms, tap foot impatiently. Challenge him to defend his work.",
                        "vocab": {
                            "masterpiece": {"pron": "/ˈmɑːstəpiːs/", "meaning": "杰作", "note": "great work of art"},
                            "prove yourself": {"pron": "/pruːv jɔːˈsɛlf/", "meaning": "证明自己", "note": "习语，展示能力"}
                        }
                    },
                    {
                        "speaker": "ZACK",
                        "line": "It's... it's not finished. Art is never finished. It's just... abandoned at some point.",
                        "acting_tip": "Hide something behind his back nervously, shuffle feet. Something special is coming.",
                        "vocab": {
                            "abandoned": {"pron": "/əˈbændənd/", "meaning": "被放弃的", "note": "left unfinished"},
                            "shuffle": {"pron": "/ˈʃʌfəl/", "meaning": "拖着脚走", "note": "to walk without lifting feet"}
                        }
                    },
                    {
                        "speaker": "EMMA",
                        "line": "Abandoned?! Young man, real artists dedicate their SOULS to their craft! They don't ABANDON!",
                        "acting_tip": "Wave hands dismissively, turn back to leave. Show growing frustration and disappointment.",
                        "vocab": {
                            "dedicate": {"pron": "/ˈdɛdɪkeɪt/", "meaning": "奉献", "note": "to give completely"},
                            "craft": {"pron": "/kræft/", "meaning": "技艺", "note": "skill and expertise"}
                        }
                    },
                    {
                        "speaker": "ZACK",
                        "line": "Wait! Look at this one! This is my grandmother's portrait! The one I painted from memory!",
                        "acting_tip": "Rush forward excitedly, unveil a touching portrait. Eyes should shine with pride.",
                        "vocab": {
                            "portrait": {"pron": "/ˈpɔːtrɪt/", "meaning": "肖像画", "note": "picture of a person"},
                            "from memory": {"pron": "/frɒm ˈmɛməri/", "meaning": "凭记忆", "note": "without looking at the subject"},
                            "unveil": {"pron": "/ʌnˈveɪl/", "meaning": "揭幕", "note": "to reveal"}
                        }
                    },
                    {
                        "speaker": "EMMA",
                        "line": "This... this is... Mr. Whiskers? This orange blob? I thought you said it was your grandmother!",
                        "acting_tip": "Look between painting and Zack repeatedly, completely confused. Recognition dawning slowly.",
                        "vocab": {
                            "recognition": {"pron": "/ˌrɛkəɡˈnɪʃən/", "meaning": "认出，认识", "note": "knowing what something is"},
                            "dawning": {"pron": "/ˈdɔːnɪŋ/", "meaning": "开始明白", "note": "gradual understanding"}
                        }
                    },
                    {
                        "speaker": "ZACK",
                        "line": "My grandmother HAS a cat named Mr. Whiskers! They're inseparable! I painted their bond!",
                        "acting_tip": "Laugh with joyful relief, point at painting explaining. Show genuine artistic passion.",
                        "vocab": {
                            "inseparable": {"pron": "/ɪnˈsɛpərəbəl/", "meaning": "形影不离的", "note": "that cannot be separated"},
                            "bond": {"pron": "/bɒnd/", "meaning": "联系，纽带", "note": "connection between people"},
                            "joyful": {"pron": "/ˈdʒɔɪfəl/", "meaning": "快乐的", "note": "full of happiness"},
                            "relief": {"pron": "/rɪˈliːf/", "meaning": "解脱，轻松", "note": "feeling better after worry"}
                        }
                    }
                ]
            },
            {
                "scene_num": 4,
                "title": "Scene 4: The Transformation",
                "dialogue": [
                    {
                        "speaker": "EMMA",
                        "line": "Their... bond? You mean to tell me this tangle of orange and purple represents LOVE?",
                        "acting_tip": "Lean in closer, squinting at the painting. Begin to see something she didn't before.",
                        "vocab": {
                            "tangle": {"pron": "/ˈtæŋɡəl/", "meaning": "缠结，混乱", "note": "mess of twisted things"},
                            "represent": {"pron": "/ˌrɛprɪˈzɛnt/", "meaning": "代表", "note": "to stand for"}
                        }
                    },
                    {
                        "speaker": "ZACK",
                        "line": "Not just love! The comfort of routine, the warmth of companionship, the chaos of family!",
                        "acting_tip": "Throw arms wide, eyes lighting up. Transform from nervous to passionate about his art.",
                        "vocab": {
                            "comfort": {"pron": "/ˈkʌmfət/", "meaning": "舒适，安慰", "note": "feeling safe and relaxed"},
                            "companionship": {"pron": "/kəmˈpæniənʃɪp/", "meaning": "友谊，陪伴", "note": "the company of friends"}
                        }
                    },
                    {
                        "speaker": "EMMA",
                        "line": "I... I need to sit down. Young man, I may have been... slightly hasty in my judgment.",
                        "acting_tip": "Gently sit on paint box, hand on forehead. Walls of professionalism crumbling.",
                        "vocab": {
                            "hasty": {"pron": "/ˈheɪsti/", "meaning": "草率的", "note": "done too quickly"},
                            "judgment": {"pron": "/ˈdʒʌdʒmənt/", "meaning": "判断，评价", "note": "opinion formed"},
                            "crumbling": {"pron": "/ˈkrʌmbəlɪŋ/", "meaning": "崩塌的", "note": "breaking apart"}
                        }
                    },
                    {
                        "speaker": "ZACK",
                        "line": "I have forty-seven paintings of my grandmother and Mr. Whiskers. Want to see them all?",
                        "acting_tip": "Grin sheepishly, gesture to mountain of canvases. Awkwardly proud moment.",
                        "vocab": {
                            "forty-seven": {"pron": "/ˈfɔːti ˈsɛvən/", "meaning": "四十七", "note": "number"},
                            "grin": {"pron": "/ɡrɪn/", "meaning": "咧嘴笑", "note": "wide smile"},
                            "sheepishly": {"pron": "/ˈʃiːpɪʃli/", "meaning": "羞怯地", "note": "embarrassed smile"}
                        }
                    },
                    {
                        "speaker": "EMMA",
                        "line": "Forty... yes. Yes, I do. Perhaps... perhaps I have some empty wall space at the gallery.",
                        "acting_tip": "Remove glasses completely, look at painting with new eyes. Big professional smile forming.",
                        "vocab": {
                            "empty": {"pron": "/ˈɛmpti/", "meaning": "空的", "note": "nothing in it"},
                            "wall space": {"pron": "/wɔːl speɪs/", "meaning": "墙面空间", "note": "room on walls"},
                            "gallery": {"pron": "/ˈɡæləri/", "meaning": "画廊", "note": "art exhibition space"}
                        }
                    },
                    {
                        "speaker": "ZACK",
                        "line": "You mean... my cat-and-grandma art will be in a REAL gallery?! I need to call my grandmother!",
                        "acting_tip": "Jump up with excitement, pull out phone, ready to share great news. Pure joy!",
                        "vocab": {
                            "real": {"pron": "/rɪəl/", "meaning": "真正的", "note": "actual, genuine"}
                        }
                    }
                ]
            }
        ]
    }
}


def init_session_state():
    """初始化session state"""
    if 'current_script' not in st.session_state:
        st.session_state.current_script = None
    if 'current_character' not in st.session_state:
        st.session_state.current_character = None
    if 'current_scene' not in st.session_state:
        st.session_state.current_scene = 0
    if 'practice_mode' not in st.session_state:
        st.session_state.practice_mode = False
    if 'show_lines' not in st.session_state:
        st.session_state.show_lines = {}


def render_header():
    """渲染页面头部"""
    st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 2rem;
    }
    .main-header h1 {
        color: white;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    .main-header p {
        color: rgba(255,255,255,0.9);
        font-size: 1.2rem;
    }
    .script-card {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        transition: transform 0.3s, box-shadow 0.3s;
        cursor: pointer;
        border: 2px solid transparent;
    }
    .script-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
        border-color: #667eea;
    }
    .script-card.selected {
        border-color: #667eea;
        background: #f0f3ff;
    }
    .dialogue-box {
        background: #f8f9fa;
        border-left: 4px solid #667eea;
        padding: 1rem;
        border-radius: 0 8px 8px 0;
        margin: 1rem 0;
    }
    .speaker-helen { color: #667eea; font-weight: bold; }
    .speaker-jim { color: #f093fb; font-weight: bold; }
    .speaker-albert { color: #ffa751; font-weight: bold; }
    .speaker-maria { color: #00b894; font-weight: bold; }
    .speaker-cesar { color: #e17055; font-weight: bold; }
    .speaker-emma { color: #636e72; font-weight: bold; }
    .speaker-zack { color: #00cec9; font-weight: bold; }
    .acting-tip {
        background: #fff3cd;
        border-left: 4px solid #ffc107;
        padding: 0.8rem;
        border-radius: 0 8px 8px 0;
        margin: 0.5rem 0;
        font-style: italic;
    }
    .vocab-box {
        background: #e8f5e9;
        border-left: 4px solid #4caf50;
        padding: 0.8rem;
        border-radius: 0 8px 8px 0;
        margin: 0.5rem 0;
    }
    .practice-mode {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
    }
    .nav-button {
        background: #667eea;
        color: white;
        border: none;
        padding: 0.8rem 2rem;
        border-radius: 25px;
        font-size: 1rem;
        cursor: pointer;
        transition: all 0.3s;
    }
    .nav-button:hover {
        background: #764ba2;
        transform: scale(1.05);
    }
    .mode-toggle {
        display: flex;
        align-items: center;
        gap: 1rem;
        padding: 1rem;
        background: white;
        border-radius: 10px;
        margin: 1rem 0;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="main-header">
        <h1>🎭 English Drama Theater</h1>
        <p>英语口语小剧场 · 沉浸式角色扮演学习</p>
    </div>
    """, unsafe_allow_html=True)


def render_script_selection():
    """渲染剧本选择页面"""
    st.markdown("### 📚 选择剧本")
    st.markdown("选择一个你感兴趣的剧本，开始你的表演之旅！")
    
    col1, col2, col3 = st.columns(3)
    
    script_names = list(SCRIPTS.keys())
    
    with col1:
        st.markdown(f"""
        <div class="script-card" onclick="window.location.reload()">
            <h4>🎨 {script_names[0]}</h4>
            <p><strong>主题：</strong>艺术评论</p>
            <p><strong>角色：</strong>艺术评论家 vs 清洁工</p>
            <p><strong>难度：</strong>⭐⭐</p>
            <p style="color:#666;font-size:0.9rem;">一个关于"深度"与"真实"的幽默故事</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button(f"选择剧本1", key="script1"):
            st.session_state.current_script = script_names[0]
            st.session_state.current_scene = 0
            st.rerun()
    
    with col2:
        st.markdown(f"""
        <div class="script-card">
            <h4>👑 {script_names[1]}</h4>
            <p><strong>主题：</strong>童话新编</p>
            <p><strong>角色：</strong>国王 vs 宫廷画师</p>
            <p><strong>难度：</strong>⭐⭐⭐</p>
            <p style="color:#666;font-size:0.9rem;">皇帝新衣的全新演绎</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button(f"选择剧本2", key="script2"):
            st.session_state.current_script = script_names[1]
            st.session_state.current_scene = 0
            st.rerun()
    
    with col3:
        st.markdown(f"""
        <div class="script-card">
            <h4>🎭 {script_names[2]}</h4>
            <p><strong>主题：</strong>艺术与生活</p>
            <p><strong>角色：</strong>画廊老板 vs 年轻画家</p>
            <p><strong>难度：</strong>⭐⭐</p>
            <p style="color:#666;font-size:0.9rem;">关于艺术本质的温馨故事</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button(f"选择剧本3", key="script3"):
            st.session_state.current_script = script_names[2]
            st.session_state.current_scene = 0
            st.rerun()


def render_character_selection():
    """渲染角色选择页面"""
    script = SCRIPTS[st.session_state.current_script]
    
    st.markdown(f"### 🎭 选择角色 - {st.session_state.current_script}")
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    characters = list(script['characters'].keys())
    
    with col1:
        char_key = characters[0]
        char = script['characters'][char_key]
        st.markdown(f"""
        <div class="script-card selected">
            <h4>👤 {char['name']}</h4>
            <p><strong>性格：</strong>{char['description']}</p>
            <p><strong>特点：</strong>{char['personality']}</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button(f"扮演 {char['name']}", key=f"char_{char_key}"):
            st.session_state.current_character = char_key
            st.session_state.current_scene = 0
            st.rerun()
    
    with col2:
        if len(characters) > 1:
            char_key = characters[1]
            char = script['characters'][char_key]
            st.markdown(f"""
            <div class="script-card selected">
                <h4>👤 {char['name']}</h4>
                <p><strong>性格：</strong>{char['description']}</p>
                <p><strong>特点：</strong>{char['personality']}</p>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"扮演 {char['name']}", key=f"char_{char_key}"):
                st.session_state.current_character = char_key
                st.session_state.current_scene = 0
                st.rerun()
    
    if st.button("← 返回剧本列表"):
        st.session_state.current_script = None
        st.rerun()


def render_practice_mode_toggle():
    """渲染练习模式切换"""
    st.markdown("""
    <div class="mode-toggle">
        <span>🎯 练习模式：隐藏台词，锻炼记忆</span>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📖 学习模式", type="secondary" if st.session_state.practice_mode else "primary"):
            st.session_state.practice_mode = False
            st.rerun()
    with col2:
        if st.button("🎯 练习模式", type="primary" if st.session_state.practice_mode else "secondary"):
            st.session_state.practice_mode = True
            st.rerun()


def render_scene_navigation():
    """渲染场景导航"""
    script = SCRIPTS[st.session_state.current_script]
    scenes = script['scenes']
    
    st.markdown("### 📜 场景导航")
    
    tabs = st.tabs([f"场景 {s['scene_num']}" for s in scenes])
    
    for idx, (tab, scene) in enumerate(zip(tabs, scenes)):
        with tab:
            if st.button(f"进入 {scene['title']}", key=f"scene_nav_{idx}"):
                st.session_state.current_scene = idx
                st.rerun()


def render_dialogue_line(line_data, line_index):
    """渲染单句对话"""
    speaker = line_data['speaker']
    line = line_data['line']
    acting_tip = line_data.get('acting_tip', '')
    vocab = line_data.get('vocab', {})
    
    speaker_class = f"speaker-{speaker.lower().replace(' ', '').replace('_', '')}"
    
    with st.container():
        st.markdown(f"""
        <div class="dialogue-box">
            <span class="{speaker_class}">【{speaker}】</span>
            <p style="font-size:1.1rem; margin: 0.5rem 0; line-height:1.6;">{line}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # 表演提示
        if acting_tip and not st.session_state.practice_mode:
            st.markdown(f"""
            <div class="acting-tip">
                <strong>🎭 表演提示：</strong>{acting_tip}
            </div>
            """, unsafe_allow_html=True)
        
        # 词汇注释
        if vocab and not st.session_state.practice_mode:
            with st.expander("📚 词汇注释"):
                for word, info in vocab.items():
                    st.markdown(f"""
                    <div class="vocab-box">
                        <strong>{word}</strong> <span style="color:#666;">{info['pron']}</span><br>
                        <em>释义：</em>{info['meaning']}<br>
                        <span style="color:#888;font-size:0.9rem;">💡 {info['note']}</span>
                    </div>
                    """, unsafe_allow_html=True)


def render_study_mode(script):
    """渲染学习模式"""
    scenes = script['scenes']
    current_scene_idx = st.session_state.current_scene
    current_scene = scenes[current_scene_idx]
    
    st.markdown(f"## 📖 {current_scene['title']}")
    st.markdown(f"**场景介绍：** {script['setting']}")
    st.markdown("---")
    
    # 场景导航按钮
    nav_cols = st.columns([1, 3, 1])
    with nav_cols[0]:
        if st.button("⬅️ 上一场景", disabled=current_scene_idx == 0):
            st.session_state.current_scene = max(0, current_scene_idx - 1)
            st.rerun()
    with nav_cols[1]:
        scene_indicator = f"场景 {current_scene_idx + 1}/{len(scenes)}"
        st.markdown(f"<p style='text-align:center;'>{scene_indicator}</p>", unsafe_allow_html=True)
    with nav_cols[2]:
        if st.button("下一场景 ➡️", disabled=current_scene_idx == len(scenes) - 1):
            st.session_state.current_scene = min(len(scenes) - 1, current_scene_idx + 1)
            st.rerun()
    
    st.markdown("---")
    
    # 对话内容
    for idx, line in enumerate(current_scene['dialogue']):
        render_dialogue_line(line, idx)
        if idx < len(current_scene['dialogue']) - 1:
            st.markdown("<hr style='margin:1rem 0; opacity:0.3;'>", unsafe_allow_html=True)


def render_practice_mode(script):
    """渲染练习模式"""
    scenes = script['scenes']
    current_scene_idx = st.session_state.current_scene
    current_scene = scenes[current_scene_idx]
    current_char = st.session_state.current_character
    
    st.markdown(f"## 🎯 练习模式 - {current_scene['title']}")
    st.markdown("**提示：先看表演提示，然后尝试回忆台词。**")
    st.markdown("---")
    
    # 场景导航按钮
    nav_cols = st.columns([1, 3, 1])
    with nav_cols[0]:
        if st.button("⬅️ 上一场景", disabled=current_scene_idx == 0, key="prev_scene"):
            st.session_state.current_scene = max(0, current_scene_idx - 1)
            st.rerun()
    with nav_cols[1]:
        scene_indicator = f"场景 {current_scene_idx + 1}/{len(scenes)}"
        st.markdown(f"<p style='text-align:center;'>{scene_indicator}</p>", unsafe_allow_html=True)
    with nav_cols[2]:
        if st.button("下一场景 ➡️", disabled=current_scene_idx == len(scenes) - 1, key="next_scene"):
            st.session_state.current_scene = min(len(scenes) - 1, current_scene_idx + 1)
            st.rerun()
    
    st.markdown("---")
    
    # 对话内容
    for idx, line in enumerate(current_scene['dialogue']):
        speaker = line['speaker']
        
        with st.container():
            st.markdown(f"**【{speaker}】**")
            
            # 表演提示（始终显示）
            acting_tip = line.get('acting_tip', '')
            if acting_tip:
                st.markdown(f"""
                <div class="acting-tip">
                    <strong>🎭 表演提示：</strong>{acting_tip}
                </div>
                """, unsafe_allow_html=True)
            
            # 台词显示/隐藏
            line_key = f"{current_scene_idx}_{idx}"
            show_button_key = f"show_{line_key}"
            
            if speaker == current_char:
                # 当前用户扮演的角色 - 可以切换显示
                if show_button_key not in st.session_state:
                    st.session_state[show_button_key] = False
                
                if st.session_state[show_button_key]:
                    st.markdown(f"""
                    <div class="dialogue-box">
                        <p style="font-size:1.1rem; margin: 0.5rem 0;">{line['line']}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    if st.button("🙈 隐藏台词", key=f"hide_{line_key}"):
                        st.session_state[show_button_key] = False
                        st.rerun()
                else:
                    st.markdown("""
                    <div style="background:#e8e8e8; padding:1rem; border-radius:8px; text-align:center; color:#888;">
                        👆 点击下方按钮查看台词
                    </div>
                    """, unsafe_allow_html=True)
                    if st.button("👁️ 显示台词", key=f"reveal_{line_key}"):
                        st.session_state[show_button_key] = True
                        st.rerun()
            else:
                # 其他角色 - 始终显示
                st.markdown(f"""
                <div class="dialogue-box">
                    <p style="font-size:1.1rem; margin: 0.5rem 0;">{line['line']}</p>
                </div>
                """, unsafe_allow_html=True)
        
        if idx < len(current_scene['dialogue']) - 1:
            st.markdown("<hr style='margin:1rem 0; opacity:0.3;'>", unsafe_allow_html=True)


def render_footer():
    """渲染页脚"""
    st.markdown("""
    <style>
    .footer {
        text-align: center;
        padding: 2rem;
        color: #888;
        font-size: 0.9rem;
        margin-top: 3rem;
    }
    </style>
    <div class="footer">
        <p>🎭 English Drama Theater · 英语口语小剧场</p>
        <p>Designed for Classroom English Practice</p>
    </div>
    """, unsafe_allow_html=True)


def main():
    """主函数"""
    st.set_page_config(
        page_title="English Drama Theater",
        page_icon="🎭",
        layout="wide"
    )
    
    init_session_state()
    render_header()
    
    # 根据状态渲染不同页面
    if st.session_state.current_script is None:
        # 剧本选择
        render_script_selection()
    elif st.session_state.current_character is None:
        # 角色选择
        render_character_selection()
    else:
        # 剧场表演页面
        script = SCRIPTS[st.session_state.current_script]
        
        st.markdown(f"### 🎬 {st.session_state.current_script}")
        st.markdown(f"**当前角色：** {st.session_state.current_character} | **扮演者：** 你")
        
        # 模式切换
        render_practice_mode_toggle()
        
        # 练习模式特殊提示
        if st.session_state.practice_mode:
            st.markdown("""
            <div style="background:#fff3cd; padding:1rem; border-radius:10px; margin:1rem 0;">
                <strong>💡 练习模式提示：</strong>练习台词时，可以先看表演提示，然后尝试回忆并说出台词。点击"显示台词"来检查自己说得对不对。
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # 场景选择
        render_scene_navigation()
        st.markdown("---")
        
        # 渲染当前场景
        if st.session_state.practice_mode:
            render_practice_mode(script)
        else:
            render_study_mode(script)
        
        st.markdown("---")
        
        # 返回按钮
        col1, col2, col3 = st.columns([1, 1, 1])
        with col1:
            if st.button("← 重新选择角色"):
                st.session_state.current_character = None
                st.rerun()
        with col2:
            if st.button("← 返回剧本列表"):
                st.session_state.current_script = None
                st.session_state.current_character = None
                st.rerun()
        with col3:
            pass
    
    render_footer()


if __name__ == "__main__":
    main()
