import re


class RuleBasedExtractor:

    def __init__(self):

        self.rules = {

            "ANTI_CHEAT_CHEATERS": [

                "cheat",
                "cheater",
                "cheaters",
                "hack",
                "hacker",
                "hackers",
                "aimbot",
                "wallhack",
                "spinbot",

                "作弊",
                "外挂",
                "神仙",

                " чит ",
                " читер ",

                "hile"
            ],

            "ANTI_CHEAT_VAC_VERIFICATION": [

                "vac",
                "vac error",
                "vac verification",
                "cannot verify game session",
                "vac无法验证"
            ],

            "MATCHMAKING_RANK_BALANCE": [

                "matchmaking",
                "ranked",
                "premier",

                "匹配",
                "优先匹配"
            ],

            "MATCHMAKING_REGIONAL": [

                "russian teammates",
                "russians",

                "俄罗斯",
                "俄国人",

                "region lock",
                "regional matchmaking"
            ],

            "PERFORMANCE_FPS": [

                "fps",
                "fps drop",
                "fps drops",
                "stutter",
                "stuttering",
                "optimization",

                "掉帧",
                "优化"
            ],

            "SERVER_LATENCY": [

                "ping",
                "lag",
                "latency",

                "延迟",
                "卡顿"
            ],

            "CONTENT_UPDATES": [

                "operation",
                "new operation",

                "大行动",

                "lack of content",
                "more content"
            ],

            "COMPETITIVE_INTEGRITY": [

                "subtick",
                "sub-tick",

                "128 tick",
                "128tick",

                "竞技"
            ],

            "GAMEPLAY_BALANCE": [

                "weapon balance",
                "gun balance",

                "平衡"
            ],

            "CRASHES": [

                "crash",
                "crashes",
                "freezes",

                "崩溃",
                "闪退"
            ],

            "VISUAL_QUALITY": [

                "graphics",
                "graphic",
                "visual",
                "lighting",
                "texture",
                "textures",
                "animation",
                "model",
                "models",
                "ugly",

                "画质",
                "图形",

                "графика"
            ],

            "BUGS": [

                "bug",
                "bugs",
                "glitch",
                "glitches",

                "错误",
                "bug"
            ],

            "COMMUNITY_TOXICITY": [

                "toxic",
                "racist",
                "racism",

                "辱骂",
                "种族歧视",

                "n word"
            ],

            "SKIN_ECONOMY": [

                "skin",
                "skins",
                "case",
                "cases",
                "knife",

                "皮肤",
                "饰品",
                "箱子",

                "gambling"
            ],

            "HORROR_EXPERIENCE": [

                "ghost",
                "scary",
                "horror",
                "afraid",
                "fear",
                "terrifying",
                "creepy",
                "girl",
                "monster"
            ],

            "HORROR_EFFECTIVENESS": [

                "not scary",
                "isn't scary",
                "isnt scary",
                "boring horror",
                "no tension",
                "not frightening",
                "horror failed",

                "не страшно",

                "不恐怖",

                "korkutucu değil"
            ],

            "GHOST_AI": [

                "ghost ai",
                "ai",
                "pathfinding",
                "stuck",
                "stuck in door",
                "ghost stuck",
                "ghost bug"
            ],

            "MULTIPLAYER_FUN": [

                "friend",
                "friends",
                "coop",
                "co-op",
                "multiplayer",
                "together",
                "roommate"
            ],

            "COOP_FEATURES": [

                "co-op",
                "coop",
                "teamwork",
                "communication",
                "voice chat",
                "text chat",
                "friends",
                "friend",
                "team",

                "кооператив",

                "合作"
            ],

            "CONTENT_REQUESTS": [

                "update",
                "maps",
                "map",
                "workshop",
                "content",
                "mod",
                "mods"
            ],

            "SERVER_CONNECTIVITY": [

                "server",
                "disconnect",
                "lag",
                "connection",
                "host"
            ],

            "AUDIO_IMMERSION": [

                "audio",
                "sound",
                "voice",
                "mic",
                "microphone",
                "hear",
                "hearing",
                "footstep",
                "footsteps"
            ],

            "REPLAYABILITY": [

                "replay",
                "replayability",
                "again",
                "hundreds of hours",
                "many hours",
                "play again",
                "keep playing"
            ],

            "IMMERSION": [

                "immersive",
                "atmosphere",
                "realistic",
                "experience",
                "immersed",
                "environment"
            ],

            "GAME_MECHANICS": [

                "emf",
                "mechanic",
                "mechanics",
                "equipment",
                "tool",
                "tools",
                "device",
                "devices",
                "relic",
                "altar",
                "ritual",

                "оборудование",

                "设备"
            ],

            "TUTORIAL_ONBOARDING": [

                "tutorial",
                "onboarding",
                "guide",
                "instruction",
                "instructions",
                "no tutorial",
                "confusing",
                "don't know what to do",
                "dont know what to do",
                "how to play",
                "not explained",
                "no explanation",
                "learn",
                "teaching",
                "training",

                "обучение",
                "непонятно",
                "как играть",

                "教程",
                "不会玩",
                "不知道怎么玩"
            ],

            "GAMEPLAY_CLARITY": [

                "boring",
                "repetitive",
                "monotonous",
                "nothing to do",
                "unclear objective",
                "no objective",
                "confusing gameplay",
                "walk around",
                "walking simulator",
                "repetitive gameplay",

                "скучно",
                "однообразно",

                "无聊",
                "重复",

                "sıkıcı"
            ],

            "MULTIPLAYER_CONNECTIVITY": [

                "cannot join",
                "can't join",
                "cant join",
                "join failed",
                "invite not working",
                "connection failed",
                "invalid error",
                "lobby",
                "host",
                "multiplayer broken",
                "co-op broken",
                "coop broken",
                "disconnect",
                "server kick",
                "unable to connect",

                "подключение",
                "лобби",
                "не могу подключиться",

                "连接失败",
                "大厅",
                "无法连接"
            ],


            "UI_UX_PROBLEMS": [

                "settings don't work",
                "settings do not work",
                "cannot apply settings",
                "apply button",
                "ui bug",
                "bad interface",
                "poor ui",
                "bad controls",
                "controls",
                "keybind",
                "brightness",
                "too dark",
                "menu bug",

                "настройки",
                "интерфейс",

                "设置",
                "界面"
            ],

            "LOCALIZATION": [

                "translation",
                "translated",
                "localization",
                "language support",
                "no chinese",
                "not translated",

                "перевод",

                "没有中文",
                "翻译",

                "çeviri"
            ],

            "HORROR_EFFECTIVENESS": [

                "not scary",
                "isn't scary",
                "isnt scary",
                "no tension",
                "not frightening",
                "not horror",
                "ghost not scary",
                "horror failed",
                "boring horror",

                "не страшно",

                "不恐怖",

                "korkutucu değil"
            ],

            "COOP_FEATURES" : [
                "voice chat",
                "text chat",
                "communication",
                "coordination",
                "coop",
                "co-op",
                "multiplayer",
                "teamwork",
                "friends"
            ],

            "GAME_MECHANICS": [
                "emf",
                "equipment",
                "tool",
                "artifact",
                "relic",
                "ghost detector",
                "mechanics",
                "device"
            ],

            "GHOST_AI": [
                "pathfinding",
                "ghost stuck",
                "ai",
                "enemy ai",
                "stuck in door",
                "stuck in wall",
                "ghost bug"
            ],

            "VISUAL_QUALITY": [
                "graphics",
                "textures",
                "lighting",
                "visual bug",
                "blue light",
                "low poly",
                "animation"
            ],

            "GENERAL_QUALITY": [

                "bad game",
                "terrible",
                "awful",
                "unplayable",
                "trash",
                "garbage",

                "говно",
                "говнище",
                "хуета",

                "屎",
                "垃圾",
                "一坨",
                "糞"
            ],

            "OPTIMIZATION": [

                "laggy",
                "fps",
                "frame drop",
                "stutter",
                "optimization",

                "卡",
                "卡顿",
                "掉帧",

                "лагает"
            ],

            "COOP_FEATURES": [

                "teamwork",
                "co-op",
                "coop",
                "communication",
                "voice chat",
                "text chat",
                "playing with friends"
            ],

            "GHOST_AI": [

                "pathfinding",
                "ghost ai",
                "ghost stuck",
                "stuck in doorway",
                "stuck in wall",
                "ghost stuck in",

                "ai"
            ],
            
        }

    def keyword_match(
        self,
        keyword,
        text
    ):

        keyword = keyword.lower()

        pattern = (
            rf"(?<!\w){re.escape(keyword)}(?!\w)"
        )

        return bool(
            re.search(
                pattern,
                text
            )
        )

    def extract(
        self,
        review_text
    ):

        review_text = str(
            review_text
        ).lower()

        found = []

        for issue_id, keywords in (
            self.rules.items()
        ):

            matched = False

            for keyword in keywords:

                if self.keyword_match(
                    keyword,
                    review_text
                ):
                    
                    print(
                        f"MATCHED: {keyword} -> {issue_id}"
                    )

                    found.append({
                        "issue_id": issue_id,
                        "sentiment": "unknown"
                    })

                    matched = True

                    break

            if matched:

                continue

        if not found:

            return {

                "issues": [

                    {

                        "issue_id":
                        "NO_ISSUE",

                        "sentiment":
                        "neutral"
                    }
                ]
            }

        return {

            "issues": found
        }