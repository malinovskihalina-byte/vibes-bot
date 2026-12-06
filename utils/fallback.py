import random


def _clean(text: str, max_len: int = 85) -> str:
    text = text.strip()
    if len(text) > max_len:
        text = text[:max_len-3] + "..."
    return text


def generate_opener(style: str, context: str) -> list[str]:
    detail = _clean(context) if context else "то, что в анкете"
    variants = [
        f"Слушай, «{detail}» — это ты специально так сделала или реально совпало?",
        f"Ок, я обычно скроллю. Но после «{detail}» уже не смог. Объяснишь почему?",
        f"Самое опасное, что я увидел: {detail}. Теперь вынужден написать.",
        f"Вопрос без подвоха: {detail} — это твоя суперсила или совпадение?",
        f"Честно пролистал кучу анкет. Зацепило именно «{detail}». Теперь любопытно.",
    ]
    return _style(random.sample(variants, 3), style)


def generate_reply(style: str, context: str) -> list[str]:
    msg = _clean(context, 55)
    variants = [
        f"«{msg}» — это максимум энтузиазма на сегодня или ещё есть запас?",
        f"Понял. Тогда мой ход: что тебя реально за multiport в последнее время?",
        f"Ок, режим минимализма. Тогда просто скажи — продолжаем или на этом всё?",
        f"Засчитано. Теперь серьёзный вопрос: что тебя бесит в переписках больше всего?",
    ]
    return _style(random.sample(variants, 3), style)


def generate_meeting(style: str, context: str) -> list[str]:
    variants = [
        "Слушай, переписка хорошая, но я лучше читаю людей вживую. Кофе на этой неделе — реалистично?",
        "Мы уже достаточно общаемся, чтобы понять, что скучно не будет. Предлагаю проверить оффлайн.",
        "Есть теория, что хорошие диалоги иногда нужно вытаскивать из телефона. Проверим?",
        "Мне нравится, как мы переписываемся. Предлагаю не затягивать и встретиться. Как смотришь?",
    ]
    return _style(random.sample(variants, 3), style)


def generate_silence(style: str, context: str) -> list[str]:
    variants = [
        "Похоже, я куда-то пропал из приоритетов. Это временно или уже приговор?",
        "Ок, сделаем вид, что пауза была частью плана. Возвращаемся?",
        "Я тут. Если диалог ещё жив — дай знак. Если нет — тоже нормально.",
        "Давно не было вестей. Просто решил проверить, не исчезла ли ты окончательно.",
    ]
    return _style(random.sample(variants, 3), style)


def generate_story(style: str, context: str) -> list[str]:
    detail = _clean(context, 60)
    variants = [
        "Это сторис выглядит как начало либо очень хорошего, либо очень интересного вечера. Уточни.",
        "Сторис засчитан. Теперь официально обязан спросить — что там дальше по сюжету?",
        f"После «{detail}» у меня только один вопрос: ты всегда такая или сегодня особый день?",
        "Ладно, ты выложила это специально, да? Ну вот, я попался.",
    ]
    return _style(random.sample(variants, 3), style)


def generate_flirt(style: str, context: str) -> list[str]:
    variants = [
        "С тобой опасно переписываться. Начинаю думать не только о том, что ответить.",
        "Ты сейчас специально так пишешь или у тебя всегда такой эффект?",
        "Мне нравится, в какую сторону мы движемся. Продолжаем?",
        "Есть ощущение, что разговор уже вышел за рамки простого общения. Ты это тоже чувствуешь?",
    ]
    return _style(random.sample(variants, 3), style)


def generate_psychologist(context: str) -> list[str]:
    return [
        "Я рядом. Можешь не торопиться и говорить столько, сколько нужно. Я тебя слышу.",
        "То, что ты сейчас чувствуешь — это нормально. Не нужно себя за это ругать. Я здесь.",
        "Спасибо, что делишься. Это требует сил. Если хочешь — можем просто помолчать, или поговорить. Как тебе легче?",
    ]


def _style(variants: list[str], style: str) -> list[str]:
    result = []
    for v in variants:
        if style == "soft":
            v = "Хей, " + v[0].lower() + v[1:] if v else v
        elif style == "bold":
            v = v.replace("Слушай,", "Слушай.").replace("?", ".")
        elif style == "flirty" and random.random() > 0.5:
            v = v.rstrip(".?") + " 😉"
        result.append(v)
    return result


def generate_fallback(mode: str, style: str, context: str) -> list[str]:
    if mode == "opener":
        return generate_opener(style, context)
    elif mode == "reply":
        return generate_reply(style, context)
    elif mode == "meeting":
        return generate_meeting(style, context)
    elif mode == "silence":
        return generate_silence(style, context)
    elif mode == "story":
        return generate_story(style, context)
    elif mode == "flirt":
        return generate_flirt(style, context)
    elif mode == "psycho":
        return generate_psychologist(context)
    return generate_opener(style, context)
