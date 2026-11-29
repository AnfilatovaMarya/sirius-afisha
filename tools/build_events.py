#!/usr/bin/env python3
"""Генератор внутренних страниц мероприятий по макету «Страница события» (Figma).
Берёт event.html как основу (шапка, стили, футер, поп-ап) и собирает event-<id>.html.
Запуск: python3 tools/build_events.py  (из папки сайта)"""
import json, re, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = (ROOT / 'event.html').read_text(encoding='utf-8')

GR = {'tech': ('#E5E4F6', '#8681D5'), 'sci': ('#F8FCFF', '#D2EAFF'), 'biz': ('#FCFBFF', '#EDE9FF'), 'edu': ('#FFF7EE', '#F8E4CB')}
FG = {'tech': '#fff', 'sci': '#423D93', 'biz': '#423D93', 'edu': '#423D93'}
BAR = {'tech': '#99C8EE', 'sci': '#423D93', 'biz': '#423D93', 'edu': '#423D93'}
DIRN = {'tech': 'Технологии', 'sci': 'Наука', 'biz': 'Бизнес', 'edu': 'Образование'}
PILL = {'open': ('#DAFDB1', '#8FEA20'), 'soon': ('#D8FBF9', '#20EAE0'), 'closed': ('#FCCCC9', '#EA3B20'),
        'select': ('#D0CEF3', '#2C2968'), 'moved': ('#FFE2C2', '#F59B23')}
FMT = {'off': 'Офлайн', 'on': 'Онлайн', 'hyb': 'Гибрид'}
IC = {
    'bubbles': '<circle cx="24" cy="40" r="9"/><circle cx="52" cy="42" r="9"/><circle cx="98" cy="20" r="9"/><circle cx="34" cy="78" r="14"/><circle cx="98" cy="78" r="14"/>',
    'coil': ''.join(f'<ellipse cx="60" cy="{y}" rx="42" ry="14"/>' for y in (18, 30, 42, 54, 66, 78, 90, 102)),
    'venn': '<circle cx="60" cy="40" r="27"/><circle cx="42" cy="72" r="27"/><circle cx="78" cy="72" r="27"/>',
    'pie': '<circle cx="52" cy="74" r="38"/><path d="M52 74V8L104 38Z"/>',
}
MONTHS = ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря']

PARK = ('Парк науки и искусства «Сириус» (Олимпийский проспект, 1), Центр информационных технологий',
        'Для прохода на площадку необходим документ, удостоверяющий личность, и электронный пропуск из личного кабинета «Сириус Онлайн».')
TECHNOPARK = ('Технопарк ИНТЦ (ФТ «Сириус», Олимпийский проспект, 1)', PARK[1])

# ---------- данные мероприятий (тексты демонстрационные, кроме лектория — он из макета) ----------
EV = [
 dict(id='lect', d='sci', b='Лекторий', l='Научно-популярный', type='Лекторий', fmt='off', who='Для всех', pay='Бесплатно',
      start=(2026, 12, 23), time='10:00 – 18:00', st='soon', status='Регистрация скоро', place='Парк науки и искусства',
      img='img/p8.jpg', pos='center 45%', alt='Парк науки и искусства «Сириус» с макетом «Бурана»',
      short='Открытые выступления о науке и технологических разработках.',
      about=['В Парке науки и искусства «Сириус» пройдет открытый научно-популярный лекторий для жителей и гостей первой федеральной территории, совмещенный с выставкой технологических проектов резидентов ИНТЦ.',
             'Ученые расскажут о том, как найти ген долгожительства, о связи «Сириуса» с космическими технологиями, как математики управляют мировыми финансами и как правильно заниматься спортом. Приглашаем к участию всех неравнодушных к науке и новым открытиям.'],
      addr=PARK, cost='Бесплатно', forwho='Для всех',
      prog=[('10:00 – 10:20', 'Официальное открытие форума'), ('10:20 – 10:40', 'Какая интеллектуальная собственность оценивается в миллионы'),
            ('10:40 – 11:00', 'Космическая программа на ФТ «Сириус»'), ('11:00 – 11:20', 'Обзор технологий 3D-печати'),
            ('11:20 – 11:40', 'Интерактивная лекция: мифы и факты о спорте и здоровье'), ('11:40 – 12:00', 'Телереабилитация в России: демонстрация новых возможностей'),
            ('12:00 – 12:20', 'Доказательные практики в психологии'), ('12:20 – 12:40', 'Нейромаркеры научения у детей с синдромом Ретта'),
            ('13:00 – 13:20', 'Гены, старение и долгожительство'), ('13:20 – 13:40', 'Лекарственные продукты передовой терапии'),
            ('13:40 – 15:00', 'Перспективные технологии для создания VR тренажеров')]),
 dict(id='expo', d='tech', b='Выставка', l='Проекты резидентов ИНТЦ', type='Выставка', fmt='off', who='Для всех', pay='Бесплатно',
      start=(2026, 12, 23), time='10:00 – 18:00', st='open', status='Регистрация до 22.12', place='Парк науки и искусства',
      img='img/p7.jpg', pos='center 60%', alt='Здание ИНТЦ «Сириус»',
      short='Знакомство с технологическими проектами резидентов ИНТЦ.',
      about=['В Парке науки и искусства «Сириус» откроется выставка технологических проектов резидентов ИНТЦ: медицинские устройства, биотехнологии, робототехника и цифровые сервисы.',
             'Разработчики сами покажут прототипы и расскажут, как идея становится продуктом. Выставка проходит в один день с научно-популярным лекторием, поэтому оба события легко совместить.'],
      addr=PARK, cost='Бесплатно', forwho='Для всех, специалистам и инвесторам',
      prog=[('10:00 – 10:30', 'Открытие выставки'), ('10:30 – 12:00', 'Экскурсии по стендам вместе с разработчиками'),
            ('12:00 – 13:00', 'Демонстрация медицинских устройств'), ('13:00 – 14:00', 'Робототехника и автономные системы'),
            ('14:00 – 15:30', 'Открытый микрофон: резиденты о своих проектах'), ('15:30 – 17:00', 'Встречи с компаниями и консультации'),
            ('17:00 – 18:00', 'Свободное посещение экспозиции')]),
 dict(id='start', d='edu', b='Хакатон «Старт»', l='Для лицеистов и гимназистов', type='Хакатон', fmt='off', who='По отбору', pay='Бесплатно',
      start=(2026, 12, 5), end=(2026, 12, 6), time='10:00 – 18:00', st='select', status='Отбор завершён', place='Образовательная площадка',
      img='img/p3.jpg', pos='center 25%', alt='Школьники работают в командах на хакатоне',
      short='Командная работа школьников над собственными ИИ-инструментами.',
      about=['Двухдневный хакатон для школьников: команды создают собственные ИИ-инструменты для учёбы, науки и городской среды. Наставниками выступают разработчики компаний-резидентов ИНТЦ.',
             'Участники прошли отбор по заявкам. Лучшие проекты получат поддержку для доработки и приглашение на демо-день резидентов.'],
      addr=('Образовательный центр «Сириус» (Олимпийский проспект, 1)', 'Участники получают пропуск на площадку через личный кабинет «Сириус Онлайн».'),
      cost='Бесплатно', forwho='Школьникам 8–11 классов по итогам отбора',
      prog=[('10:00 – 10:30', 'Открытие и знакомство с наставниками', '5 декабря'), ('10:30 – 12:00', 'Разбор задач и формирование команд'),
            ('12:00 – 18:00', 'Работа над проектами'), ('10:00 – 14:00', 'Доработка прототипов с наставниками', '6 декабря'),
            ('15:00 – 17:00', 'Защита проектов перед жюри'), ('17:30 – 18:00', 'Награждение победителей')]),
 dict(id='ctrl', d='edu', b='Ctrl+Vibe', l='Мобильная разработка', type='Хакатон', fmt='off', who='По отбору', pay='Бесплатно',
      start=(2026, 12, 18), end=(2026, 12, 20), time='10:00 – 18:00', st='moved', status='Перенесено с 11.12', place='Учебная площадка',
      img='img/p6.jpg', pos='center 20%', alt='Участники хакатона Ctrl+Vibe',
      short='Практический хакатон по созданию цифровых продуктов.',
      about=['Практический хакатон по мобильной разработке: за три дня команды проходят путь от идеи до работающего прототипа приложения. Задачи предлагают компании-резиденты ИНТЦ.',
             'Хакатон перенесён с 11 декабря на 18–20 декабря. Зарегистрированным участникам не нужно подавать заявку повторно: новая дата уже есть в личном кабинете.'],
      addr=('Учебная площадка ИНТЦ «Сириус» (Олимпийский проспект, 1)', 'Возьмите с собой ноутбук и зарядное устройство. Питание на площадке предусмотрено.'),
      cost='Бесплатно', forwho='Студентам и старшеклассникам',
      prog=[('10:00 – 11:00', 'Открытие и разбор кейсов', '18 декабря'), ('11:00 – 18:00', 'Командная работа с менторами'),
            ('10:00 – 13:00', 'Промежуточные показы', '19 декабря'), ('13:00 – 18:00', 'Разработка прототипов'),
            ('10:00 – 13:00', 'Финальная доработка', '20 декабря'), ('14:00 – 16:00', 'Защита проектов'), ('16:30 – 17:00', 'Награждение')]),
 dict(id='hotel', d='tech', b='Технологии будущего', l='Гостиничная индустрия', type='Форум', fmt='hyb', who='Для всех', pay='Платно',
      start=(2026, 12, 15), time='10:00 – 17:00', st='open', status='Регистрация до 13.12', place='Конференц-площадка',
      img='img/p1.jpg', pos='center 30%', alt='Гостиница на федеральной территории «Сириус»',
      short='Технологические решения для гостеприимства и туризма: цифровые сервисы и автоматизация.',
      about=['Форум о цифровых решениях для гостеприимства и туризма: автоматизация отелей, сервисы для гостей, работа с данными и энергоэффективность зданий.',
             'Резиденты ИНТЦ и представители гостиничных сетей покажут работающие внедрения и обсудят, какие технологии окупаются уже сегодня. Участвовать можно очно или онлайн.'],
      addr=('Конференц-зал Технопарка ИНТЦ (ФТ «Сириус», Олимпийский проспект, 1)', 'Онлайн-участники получат ссылку на трансляцию в личном кабинете «Сириус Онлайн».'),
      cost='Очно — 5 000 ₽, онлайн — бесплатно', forwho='Для всех, специалистам гостиничной отрасли',
      prog=[('10:00 – 10:30', 'Открытие форума'), ('10:30 – 11:30', 'Пленарная сессия «Отель будущего: чего ждёт гость в 2030 году»'),
            ('11:45 – 13:00', 'Цифровые сервисы для гостей'), ('14:00 – 15:00', 'Автоматизация и управление отелем на данных'),
            ('15:15 – 16:15', 'Энергоэффективные технологии в гостиничных зданиях'), ('16:15 – 17:00', 'Нетворкинг')]),
 dict(id='conf', d='sci', b='Конференция ИНТЦ', l='Обмен практиками', type='Конференция', fmt='on', who='Для всех', pay='Бесплатно',
      start=(2026, 12, 17), time='11:00 – 16:00', st='open', status='Регистрация до 16.12', place='Видеоконференция', icon='venn',
      short='Обмен практиками развития инновационных научно-технологических центров.',
      about=['Онлайн-конференция управляющих компаний и резидентов инновационных научно-технологических центров России. Участники делятся опытом: как привлекать резидентов, развивать инфраструктуру и связывать науку с индустрией.',
             'Трансляция пройдёт в личном кабинете «Сириус Онлайн», вопросы спикерам можно задать в чате.'],
      addr=('Онлайн, личный кабинет «Сириус Онлайн»', 'Ссылка на трансляцию появится в личном кабинете за час до начала.'),
      cost='Бесплатно', forwho='Для всех, командам ИНТЦ и технопарков',
      prog=[('11:00 – 11:15', 'Приветствие участников'), ('11:15 – 12:30', 'Модели развития ИНТЦ'),
            ('12:45 – 14:00', 'Инфраструктура для наукоёмких компаний'), ('14:30 – 15:30', 'Кейсы резидентов: от лаборатории к рынку'),
            ('15:30 – 16:00', 'Итоги и ответы на вопросы')]),
 dict(id='meet', d='biz', b='Встреча резидентов', l='Новые проекты', type='Встреча', fmt='off', who='Резидентам', pay='Бесплатно',
      start=(2026, 12, 3), time='16:00 – 19:00', st='open', status='Регистрация до 02.12', place='Технопарк ИНТЦ', icon='bubbles',
      short='Резиденты ИНТЦ представляют новые проекты и обсуждают совместные задачи.',
      about=['Регулярная встреча резидентов ИНТЦ «Сириус». Новые компании представляют свои проекты, а участники ищут партнёров и обсуждают совместные задачи.',
             'Формат камерный: короткие презентации, вопросы и свободное общение. Можно прийти со своим запросом на партнёрство.'],
      addr=TECHNOPARK, cost='Бесплатно', forwho='Резидентам ИНТЦ',
      prog=[('16:00 – 16:15', 'Приветствие и новости ИНТЦ'), ('16:15 – 17:30', 'Презентации новых резидентов'),
            ('17:30 – 18:00', 'Запросы на партнёрство'), ('18:00 – 19:00', 'Нетворкинг')]),
 dict(id='accel', d='biz', b='Акселератор «Сириус»', l='Интенсив для команд', type='Интенсив', fmt='hyb', who='Резидентам', pay='Бесплатно',
      start=(2026, 12, 8), end=(2026, 12, 9), time='10:00 – 18:00', st='closed', status='Регистрация закрыта', place='Университет «Сириус»', icon='coil',
      short='Интенсив для команд резидентов и научных коллективов.',
      about=['Двухдневный интенсив для команд резидентов и научных коллективов: упаковка технологического проекта, модель выхода на рынок и подготовка к встрече с инвестором.',
             'Команды работают в малых группах с трекерами. Регистрация закрыта, набор в следующий поток откроется весной.'],
      addr=('Университет «Сириус» (Олимпийский проспект, 1)', 'Онлайн-участники подключаются через личный кабинет «Сириус Онлайн».'),
      cost='Бесплатно', forwho='Резидентам и научным коллективам',
      prog=[('10:00 – 11:00', 'Знакомство с трекерами', '8 декабря'), ('11:00 – 13:00', 'Ценностное предложение и рынок'),
            ('14:00 – 18:00', 'Работа в группах'), ('10:00 – 12:00', 'Финансовая модель проекта', '9 декабря'),
            ('12:00 – 14:00', 'Подготовка питча'), ('15:00 – 18:00', 'Питч-сессия с экспертами')]),
 dict(id='pharma', d='sci', b='Фармфорум «Россия — Китай»', l='Международный, Шанхай', type='Международный форум', fmt='hyb', who='Для всех', pay='Платно',
      start=(2027, 1, 22), time='09:00 – 18:00', st='soon', status='Регистрация скоро', place='Шанхай', icon='pie',
      short='Клинические исследования, регулирование и партнёрство в фармацевтике. Можно участвовать онлайн.',
      about=['Международный форум о сотрудничестве России и Китая в фармацевтике: клинические исследования, регулирование, локализация производства и совместные разработки.',
             'ИНТЦ «Сириус» представит резидентов, которые разрабатывают лекарственные препараты. Участвовать можно очно в Шанхае или онлайн.'],
      addr=('Шанхай, Китай', 'Площадка и условия поездки появятся вместе с открытием регистрации. Время в программе — местное.'),
      cost='Очно — платно, онлайн — бесплатно', forwho='Для всех, фармкомпаниям и исследователям',
      prog=[('09:00 – 09:30', 'Открытие форума'), ('09:30 – 11:00', 'Пленарная сессия'),
            ('11:30 – 13:00', 'Клинические исследования: общие стандарты'), ('14:00 – 15:30', 'Регулирование и регистрация препаратов'),
            ('15:30 – 17:00', 'Презентации резидентов ИНТЦ'), ('17:00 – 18:00', 'Деловые встречи')]),
]
# основная страница форума остаётся event.html — нужна только для блока «Ещё»
INNOV = dict(id='innov', d='tech', b='Сириус Инновации', l='Технологический форум', type='Форум', fmt='off', who='Для всех', pay='Бесплатно',
             start=(2026, 12, 10), end=(2026, 12, 11), st='open', status='Регистрация до 08.12', place='Технопарк ИНТЦ',
             img='img/p5.jpg', pos='center 35%', short='Форум о выводе технологий на рынок и деловой кооперации. Для технологических компаний, стартапов и инвесторов.')
ALL = [INNOV] + EV

def href(e): return 'event.html' if e['id'] == 'innov' else f"event-{e['id']}.html"
def esc(s): return html.escape(str(s), quote=True)
def nb(s): return re.sub(r'(^|[\s(«])(для|и|в|во|с|со|о|об|на|по|к|ко|от|до|из|за|у|а|но|не)\s+', lambda m: m.group(1) + m.group(2) + ' ', s, flags=re.I)
def ddmm(t): return f'{t[2]:02d}.{t[1]:02d}'
def when_long(e):
    s, en = e['start'], e.get('end')
    if en: return f"{s[2]}–{en[2]} {MONTHS[s[1]-1]} {s[0]} г."
    return f"{s[2]} {MONTHS[s[1]-1]} {s[0]} г."
def when_short(e):
    s, en = e['start'], e.get('end')
    return f"{s[2]}–{en[2]} {MONTHS[s[1]-1]}" if en else f"{s[2]} {MONTHS[s[1]-1]}"

def more_item(e):
    d = e['d']; tech = d == 'tech'
    it = dict(id=e['id'], href=href(e), desc=e['short'], when=when_short(e), dir=DIRN[d], b=e['b'], l=e['l'], type=e['type'],
              fmt=FMT[e['fmt']], place=e['place'], cond=f"{e['who']}, {e['pay'].lower()}",
              d=[ddmm(e['start'])] + ([ddmm(e['end'])] if e.get('end') else []),
              st=[*PILL[e['st']], e['status']], g=list(GR[d]), fg=FG[d],
              tag=['#fff', '#423D93'] if tech else ['#423D93', '#fff'], bar=BAR[d])
    if e.get('img'): it.update(img=e['img'], pos=e['pos'])
    else: it['icon'] = IC[e['icon']]
    return it

def pick_more(cur):
    same = [e for e in ALL if e['id'] != cur['id'] and e['start'][:2] == cur['start'][:2]]
    rest = [e for e in ALL if e['id'] != cur['id'] and e not in same]
    pool = sorted(same, key=lambda e: abs((e['start'][2]) - cur['start'][2])) + rest
    return pool[:3], (len(same) >= 3)

CSS = r"""
/* ---- внутренняя страница по макету «Страница события» ---- */
.ev-top{display:flex;margin-top:20px;min-height:500px;background:linear-gradient(180deg,var(--g1),var(--g2));color:var(--fg)}
.ev-top--tech{background:linear-gradient(90deg,var(--g1),var(--g2) 62%)}
.ev-top__media{position:relative;flex:0 0 49%;padding:20px 0 20px 20px}
.ev-top__media .ph{min-height:460px;height:100%}
.ev-top__media .ico{inset:20px 0 20px 20px;color:var(--fg)}
.ev-top__media .ico svg{inset:12%;width:76%;height:76%}
.ev-top__body{flex:1;display:flex;flex-direction:column;align-items:flex-start;padding:20px 22px 22px}
.ev-top__when{margin:0;font-size:20px;line-height:1.5}
.ev-top__when span{display:block}
.ev-top__when small{display:block;font-size:14px;margin-top:4px;opacity:.85}
.ev-top .pill{margin-top:14px}
.ev-top .tags{margin:auto 0 18px}
.ev-top .tag{height:28px;padding:0 10px;font-size:13px;font-weight:500}
.ev-top__title{margin:0;line-height:1.05;letter-spacing:-.005em;text-wrap:balance}
.ev-top__title span{display:block;font-size:clamp(28px,2.6vw,38px);font-weight:400}
.ev-top__title b{display:block;margin-top:2px;font-size:clamp(38px,3.9vw,56px);font-weight:700}
.ev-prog2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 var(--gap);margin-top:18px}
.ev-prog2 ol{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:26px}
.ev-prog2 li{display:grid;grid-template-columns:clamp(200px,17vw,250px) minmax(0,1fr);gap:20px;align-items:baseline}
.ev-prog2 time{font-size:clamp(28px,2.6vw,38px);line-height:1;white-space:nowrap}
.ev-prog2 h3{margin:0;font-size:17px;font-weight:600;line-height:1.3}
.ev-prog2 .ev-day{grid-column:1/-1;margin:10px 0 -10px;padding-top:12px;border-top:2px solid var(--ink);font-size:14px;font-weight:600}
.ev-prog2 li:first-child.ev-day{margin-top:0}
.ev-top__btn{display:inline-flex;align-items:center;justify-content:center;min-width:240px;height:44px;margin-top:26px;padding:0 24px;background:var(--tagc);color:var(--tagt);font-size:15px;font-weight:600;text-decoration:none;transition:opacity .2s}
.ev-top__btn:hover{opacity:.88}
.ev-top__btn[aria-disabled=true]{background:none;color:var(--fg);border:2px solid var(--fg);pointer-events:none}
.ev-card .ev-top__btn{align-self:flex-start;margin-top:22px}
.btn-main[aria-disabled=true]{background:none;color:var(--ink);border:2px solid var(--ink);pointer-events:none}
@media (max-width:980px){
  .ev-top,.ev-top--tech{flex-direction:column;background:linear-gradient(180deg,var(--g1),var(--g2))}
  .ev-top--tech{background:linear-gradient(180deg,var(--g1),var(--g2) 45%)}
  .ev-top__media{flex-basis:auto;padding:20px 20px 0}.ev-top__media .ph{min-height:0;aspect-ratio:4/3}
  .ev-top__media .ico{position:relative;inset:auto;aspect-ratio:4/3}
  .ev-top .tags{margin-top:28px}
  .ev-prog2{grid-template-columns:minmax(0,1fr);gap:26px}
}
@media (max-width:600px){.ev-prog2 li{grid-template-columns:minmax(0,1fr);gap:6px}.ev-prog2 time{font-size:26px}}
"""

def hero(e):
    d = e['d']; tech = d == 'tech'
    style = (f"--g1:{GR[d][0]};--g2:{GR[d][1]};--fg:{FG[d]};--tagc:{'#fff' if tech else '#423D93'};--tagt:{'#423D93' if tech else '#fff'};"
             f"--pb:{PILL[e['st']][0]};--pd:{PILL[e['st']][1]}")
    if e.get('img'):
        media = f'<div class="ph"><img src="{e["img"]}" alt="{esc(e["alt"])}" style="object-position:{e["pos"]}"></div>'
    else:
        media = f'<div class="ico"><svg viewBox="0 0 120 120" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round" aria-hidden="true">{IC[e["icon"]]}</svg></div>'
    moved = '<small>Новая дата, перенесено с 11 декабря</small>' if e['st'] == 'moved' else ''
    tags = ''.join(f'<span class="tag tag--fill">{esc(t)}</span>' for t in (e['who'], FMT[e['fmt']], e['pay']))
    return f'''<section class="ev-top{' ev-top--tech' if tech else ''}" aria-label="Главное о событии" style="{style}">
      <div class="ev-top__media">{media}</div>
      <div class="ev-top__body">
        <p class="ev-top__when"><span>{when_long(e)}</span><span>{e['time']}</span>{moved}</p>
        <span class="pill"><i></i>{esc(e['status'])}</span>
        <div class="tags">{tags}</div>
        <h1 class="ev-top__title"><span>{nb(esc(e['l']))}</span><b>{nb(esc(e['b']))}</b></h1>
        {cta(e).replace('btn-main', 'ev-top__btn')}
      </div>
    </section>'''

def program(e):
    rows = []
    for p in e['prog']:
        t, title = p[0], p[1]
        day = f'<li class="ev-day">{esc(p[2])}</li>' if len(p) > 2 else ''
        rows.append(day + f'<li><time>{t}</time><h3>{nb(esc(title))}</h3></li>')
    # делим на две колонки; если есть дни — не разрываем день
    groups = []
    for p, r in zip(e['prog'], rows):
        if len(p) > 2 or not groups: groups.append([])
        groups[-1].append(r)
    if len(groups) == 1:
        half = (len(rows) + 1) // 2; left, right = rows[:half], rows[half:]
    else:
        left, right, n = [], [], 0
        for g in groups:
            (left if n < len(rows) / 2 else right).extend(g); n += len(g)
    return f'<div class="ev-prog2"><ol>{"".join(left)}</ol><ol>{"".join(right)}</ol></div>'

def cta(e):
    if e['st'] in ('closed', 'select'): btn = f'<a class="btn-main" aria-disabled="true">{"Отбор завершён" if e["st"] == "select" else "Регистрация закрыта"}</a>'
    elif e['st'] == 'soon': btn = '<a class="btn-main" aria-disabled="true">Регистрация скоро</a>'
    else: btn = '<a class="btn-main" href="https://auth.sirius.online/" target="_blank" rel="noopener">Участвовать</a>'
    return btn

def article(e):
    about = ''.join(f'<p class="ev-text">{nb(esc(p))}</p>' for p in e['about'])
    share = re.search(r'<button class="share".*?</button>', BASE, re.S).group(0)
    return f'''<article>
    {hero(e)}

    <section class="ev-sec">
      <div>
        <h2 class="ev-h">О событии</h2>
        {about}
      </div>
      <div class="ev-facts">
        <div style="grid-column:1/-1">
          <h2 class="ev-h">Адрес проведения</h2>
          <p class="ev-val" style="margin:0">{nb(esc(e['addr'][0]))}</p>
          <p class="ev-note">{nb(esc(e['addr'][1]))}</p>
        </div>
        <div><h2 class="ev-h">Стоимость участия</h2><p class="ev-val" style="margin:0">{esc(e['cost'])}</p></div>
        <div><h2 class="ev-h">Для кого</h2><p class="ev-val" style="margin:0">{nb(esc(e['forwho']))}</p></div>
      </div>
    </section>

    <section class="ev-prog" aria-label="Программа">
      <h2 class="ev-h">Программа мероприятия</h2>
      {program(e)}
    </section>

    <div class="ev-cta">
      {cta(e)}
      {share}
      <span class="toast" id="toast" role="status"></span>
    </div>
  </article>'''

def with_more(page, cur):
    items, same_month = pick_more(cur)
    arr = 'const MORE = ' + json.dumps([more_item(x) for x in items], ensure_ascii=False, indent=0).replace('\n', '') + ';'
    page = re.sub(r'const MORE = \[.*?\];', lambda m: arr, page, count=1, flags=re.S)
    head = f'Ещё в {"декабре" if cur["start"][1] == 12 else "январе"}' if same_month else 'Другие события'
    page = re.sub(r'<h2 class="month__h">[^<]*</h2>', f'<h2 class="month__h">{head}</h2>', page, count=1)
    page = re.sub(r'<section class="ev-more" aria-label="[^"]*">', f'<section class="ev-more" aria-label="{head}">', page, count=1)
    return page

# ссылки в карточках «Ещё» и в поп-апе ведут на страницы событий
base = BASE
base = base.replace('<a class="card__title card__link" href="index.html">', '<a class="card__title card__link" href="${e.href}">')
base = base.replace('<a class="lnk" href="index.html" aria-label="Открыть в афише">', '<a class="lnk" href="${e.href}" aria-label="Открыть страницу события">')
base = base.replace('<a class="pop__btn" href="index.html">Подробнее</a>', '<a class="pop__btn" href="${e.href}">Подробнее</a>')
base = re.sub(r'\n/\* ---- внутренняя страница.*?(?=</style>)', '', base, flags=re.S)
base = base.replace('</style>', CSS + '</style>', 1)

# event.html: только блок «Ещё» (герой не трогаем)
if 'ev-top__btn' not in base.split('<article>')[1].split('</section>')[0]:
    base = base.replace('<div class="card__foot"><span class="pill"><i></i>Регистрация до 08.12</span>', '<a class="ev-top__btn" href="https://auth.sirius.online/" target="_blank" rel="noopener">Участвовать</a>\n        <div class="card__foot"><span class="pill"><i></i>Регистрация до 08.12</span>', 1)
(ROOT / 'event.html').write_text(with_more(base, INNOV), encoding='utf-8')

for e in EV:
    full = f"{e['l']} «{e['b']}»" if '«' not in e['b'] else f"{e['l']} {e['b']}"
    crumb = f"{e['b']} — {e['l'].lower()}" if e['id'] != 'lect' else 'Научно-популярный лекторий'
    p = base
    p = re.sub(r'<title>.*?</title>', f'<title>{esc(e["b"])} — {esc(e["l"])} — Цифровая афиша Сириус</title>', p, count=1)
    p = re.sub(r'<span aria-current="page" style="font-weight:600">.*?</span>', f'<span aria-current="page" style="font-weight:600">{esc(crumb)}</span>', p, count=1)
    p = re.sub(r'<article>.*?</article>', lambda m: article(e), p, count=1, flags=re.S)
    p = with_more(p, e)
    (ROOT / f"event-{e['id']}.html").write_text(p, encoding='utf-8')
    print('ok', f"event-{e['id']}.html")
