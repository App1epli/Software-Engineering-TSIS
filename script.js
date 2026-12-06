const translations = {
  ru: {
    'nav.about': 'Обо мне', 'nav.work': 'Проекты', 'nav.path': 'Путь', 'nav.connect': 'Связаться',
    'theme.dark': 'Тёмная', 'theme.light': 'Светлая',
    'hero.eyebrow': 'Открытый профиль · 2026', 'hero.titleStart': 'Привет, я', 'hero.lede': 'Создаю цифровые вещи с любопытством к деталям — от web development до маленьких экспериментов, которые хочется довести до рабочего состояния.', 'hero.primary': 'Посмотреть проекты', 'hero.secondary': 'Открыть GitHub', 'hero.status': 'Собираю идеи в код', 'hero.location': 'публичный профиль',
    'stack.label': 'Сейчас изучаю', 'about.eyebrow': 'Контекст', 'about.title': 'Профиль в нескольких точках.', 'about.intro': 'Здесь только то, что уже опубликовано открыто: учебный фокус, стек и проекты. Личные данные остаются за пределами сайта.', 'about.cardOneTitle': 'Фокус', 'about.cardOneText': 'Web development и объектно-ориентированное программирование — два направления, которые сейчас формируют мою базу.', 'about.cardTwoTitle': 'Инструменты', 'about.cardTwoText': 'Angular, Java и JavaScript — практический стек из открытого профиля, который превращает идеи в интерфейсы и рабочую логику.', 'about.cardThreeTitle': 'Принцип', 'about.cardThreeText': 'Учиться через сборку: пробовать, разбираться в деталях, оставлять работающий результат и возвращаться к нему с новым взглядом.',
    'work.eyebrow': 'Работа и эксперименты', 'work.title': 'Проекты, у которых есть характер.', 'work.all': 'Все репозитории', 'work.filterAll': 'Все', 'work.filterWeb': 'Web & APIs', 'work.filterInfra': 'DevOps & базы', 'work.filterPersonal': 'Личные', 'work.toolsLabel': 'Инструменты', 'work.featureMeta': '01 / КОМАНДНЫЙ ПРОЕКТ', 'work.featureText': 'Командное full-stack приложение для студентов: объявления, поиск, бронирование, сообщения и демонстрационный checkout без реальных платежей. В работе использованы Python, Flask, PostgreSQL, Docker и GitHub Actions.', 'work.openDemo': 'Открыть demo', 'work.openRepository': 'GitHub repo', 'work.teamProject': 'КОМАНДНЫЙ ПРОЕКТ', 'work.personalProject': 'ЛИЧНЫЙ ПРОЕКТ', 'work.mangaText': 'Full-stack каталог манги с Angular, TypeScript, Django REST Framework, JWT-аутентификацией, рейтингами и личными списками.', 'work.devopsText': 'Командный репозиторий для практики DevOps-подходов и инженерной инфраструктуры с Docker, GitLab CI/CD, Linux и YAML.', 'work.shardingText': 'Практика распределённых данных и масштабирования PostgreSQL с SQL, Docker и sharding.', 'work.sqlText': 'Репозиторий с практикой SQL, PostgreSQL, схем данных и миграций базы данных.', 'work.ansibleText': 'Практика автоматизации конфигурации и повторяемых инженерных задач с Ansible, YAML и Linux.', 'work.dynamicText': 'Личный проект вокруг GitHub: песочница для динамического интерфейса на HTML, CSS и JavaScript с экспериментами вокруг GitHub API.', 'work.repoText': 'Профильный репозиторий с описанием интересов и текущего стека.',
    'path.eyebrow': 'Движение', 'path.title': 'Не финальная точка. Рабочая версия.', 'path.nowLabel': 'Сейчас', 'path.nowTitle': 'Укрепляю web-базу', 'path.nowText': 'Изучаю web development и OOP, практикуюсь с Angular, Java и JavaScript.', 'path.nextLabel': 'Следующий шаг', 'path.nextTitle': 'Больше законченных вещей', 'path.nextText': 'Собрать больше проектов, в которых понятны не только технологии, но и мысль за интерфейсом.', 'path.alwaysLabel': 'Всегда', 'path.alwaysTitle': 'Оставаться любопытным', 'path.alwaysText': 'Сохранять пространство для экспериментов, новых инструментов и неожиданных решений.',
    'connect.eyebrow': 'Открытые двери', 'connect.title': 'Есть идея? Давайте начнём с ссылки.', 'connect.text': 'Самый удобный способ связаться — написать через один из публичных профилей.', 'footer.role': 'developer in progress', 'footer.privacy': 'Сайт использует только открытые данные профилей.'
  },
  kz: {
    'nav.about': 'Мен туралы', 'nav.work': 'Жобалар', 'nav.path': 'Жолым', 'nav.connect': 'Байланысу',
    'theme.dark': 'Қараңғы', 'theme.light': 'Ашық',
    'hero.eyebrow': 'Ашық профиль · 2026', 'hero.titleStart': 'Сәлем, мен', 'hero.lede': 'Бөлшектерге қызығушылықпен цифрлық дүниелер жасаймын — web development-тен бастап, жұмыс істейтін деңгейге жеткізгім келетін шағын тәжірибелерге дейін.', 'hero.primary': 'Жобаларды көру', 'hero.secondary': 'GitHub ашу', 'hero.status': 'Ойларды кодқа айналдырамын', 'hero.location': 'ашық профиль',
    'stack.label': 'Қазір үйреніп жүрмін', 'about.eyebrow': 'Контекст', 'about.title': 'Бірнеше қырдан құралған профиль.', 'about.intro': 'Мұнда ашық жарияланған ақпарат қана бар: оқу бағыты, технологиялар және жобалар. Жеке деректер сайтта көрсетілмейді.', 'about.cardOneTitle': 'Бағыт', 'about.cardOneText': 'Web development пен объектіге бағытталған бағдарламалау — қазір білімімнің негізін қалыптастырып жатқан екі бағыт.', 'about.cardTwoTitle': 'Құралдар', 'about.cardTwoText': 'Angular, Java және JavaScript — идеяларды интерфейс пен жұмыс істейтін логикаға айналдыратын ашық профильдегі негізгі стек.', 'about.cardThreeTitle': 'Ұстаным', 'about.cardThreeText': 'Құрастыру арқылы үйрену: байқап көру, бөлшектерді түсіну, жұмыс істейтін нәтиже қалдыру және оған жаңа көзқараспен қайта оралу.',
    'work.eyebrow': 'Жұмыс және тәжірибелер', 'work.title': 'Өзіндік мінезі бар жобалар.', 'work.all': 'Барлық репозиторий', 'work.filterAll': 'Барлығы', 'work.filterWeb': 'Web & APIs', 'work.filterInfra': 'DevOps және деректер', 'work.filterPersonal': 'Жеке', 'work.toolsLabel': 'Құралдар', 'work.featureMeta': '01 / ТОПТЫҚ ЖОБА', 'work.featureText': 'Студенттерге арналған командалық full-stack қосымша: хабарландырулар, іздеу, брондау, хабарламалар және нақты төлемсіз демонстрациялық checkout. Python, Flask, PostgreSQL, Docker және GitHub Actions қолданылды.', 'work.openDemo': 'Demo ашу', 'work.openRepository': 'GitHub repo', 'work.teamProject': 'ТОПТЫҚ ЖОБА', 'work.personalProject': 'ЖЕКЕ ЖОБА', 'work.mangaText': 'Angular, TypeScript, Django REST Framework және JWT-аутентификациясы бар, рейтинг пен жеке тізімдері бар full-stack манга каталогы.', 'work.devopsText': 'Docker, GitLab CI/CD, Linux және YAML арқылы DevOps тәсілдері мен инженерлік инфрақұрылымды үйренуге арналған командалық репозиторий.', 'work.shardingText': 'SQL, Docker және sharding көмегімен таратылған деректер архитектурасы мен PostgreSQL масштабтау тәжірибесі.', 'work.sqlText': 'SQL, PostgreSQL, деректер схемалары және дерекқор миграциялары бойынша тәжірибе репозиторийі.', 'work.ansibleText': 'Ansible, YAML және Linux арқылы конфигурацияны автоматтандыру және қайталанатын инженерлік тапсырмалар тәжірибесі.', 'work.dynamicText': 'GitHub айналасындағы жеке жоба: HTML, CSS және JavaScript-тегі динамикалық интерфейс пен GitHub API тәжірибесіне арналған sandbox.', 'work.repoText': 'Қызығушылықтар мен қазіргі стек сипатталған профильдік репозиторий.',
    'path.eyebrow': 'Қозғалыс', 'path.title': 'Соңғы нүкте емес. Жұмыс нұсқасы.', 'path.nowLabel': 'Қазір', 'path.nowTitle': 'Web негізін күшейтіп жүрмін', 'path.nowText': 'Web development пен OOP оқып, Angular, Java және JavaScript арқылы тәжірибе жасап жүрмін.', 'path.nextLabel': 'Келесі қадам', 'path.nextTitle': 'Көбірек аяқталған жұмыс', 'path.nextText': 'Интерфейстің артындағы ойы мен технологиясы бірдей түсінікті болатын көбірек жоба жасау.', 'path.alwaysLabel': 'Әрқашан', 'path.alwaysTitle': 'Қызығушылықты сақтау', 'path.alwaysText': 'Тәжірибелерге, жаңа құралдарға және күтпеген шешімдерге орын қалдыру.',
    'connect.eyebrow': 'Ашық есік', 'connect.title': 'Идея бар ма? Сілтемеден бастайық.', 'connect.text': 'Байланысудың ең ыңғайлы жолы — ашық профильдердің бірі арқылы жазу.', 'footer.role': 'даму үстіндегі developer', 'footer.privacy': 'Сайтта профильдердегі ашық деректер ғана қолданылады.'
  },
  en: {
    'nav.about': 'About', 'nav.work': 'Work', 'nav.path': 'Path', 'nav.connect': 'Connect',
    'theme.dark': 'Dark', 'theme.light': 'Light',
    'hero.eyebrow': 'Open profile · 2026', 'hero.titleStart': 'Hi, I’m', 'hero.lede': 'I build digital things with a curiosity for details — from web development to small experiments I want to push all the way to working.', 'hero.primary': 'See projects', 'hero.secondary': 'Open GitHub', 'hero.status': 'Turning ideas into code', 'hero.location': 'public profile',
    'stack.label': 'Currently learning', 'about.eyebrow': 'Context', 'about.title': 'A profile in a few signals.', 'about.intro': 'Only what is already public lives here: learning focus, tools and projects. Personal details stay outside the site.', 'about.cardOneTitle': 'Focus', 'about.cardOneText': 'Web development and object-oriented programming — two directions currently shaping my foundation.', 'about.cardTwoTitle': 'Tools', 'about.cardTwoText': 'Angular, Java and JavaScript — the open-profile stack I use to turn ideas into interfaces and working logic.', 'about.cardThreeTitle': 'Principle', 'about.cardThreeText': 'Learn by building: try things, understand the details, leave a working result, then return to it with fresh eyes.',
    'work.eyebrow': 'Work and experiments', 'work.title': 'Projects with a point of view.', 'work.all': 'All repositories', 'work.filterAll': 'All', 'work.filterWeb': 'Web & APIs', 'work.filterInfra': 'DevOps & data', 'work.filterPersonal': 'Personal', 'work.toolsLabel': 'Tools used', 'work.featureMeta': '01 / TEAM PROJECT', 'work.featureText': 'A team full-stack app for students: listings, search, reservations, messaging and a demo checkout with no real payments. Built with Python, Flask, PostgreSQL, Docker and GitHub Actions.', 'work.openDemo': 'Open demo', 'work.openRepository': 'GitHub repo', 'work.teamProject': 'TEAM PROJECT', 'work.personalProject': 'PERSONAL PROJECT', 'work.mangaText': 'A full-stack manga catalogue with Angular, TypeScript, Django REST Framework, JWT authentication, ratings and personal reading lists.', 'work.devopsText': 'A team repository for practicing DevOps approaches and engineering infrastructure with Docker, GitLab CI/CD, Linux and YAML.', 'work.shardingText': 'Practice with distributed data architecture and PostgreSQL scaling using SQL, Docker and sharding.', 'work.sqlText': 'A repository for practicing SQL, PostgreSQL, data schemas and database migrations.', 'work.ansibleText': 'Practice with configuration automation and repeatable engineering tasks using Ansible, YAML and Linux.', 'work.dynamicText': 'A personal GitHub project: a sandbox for a dynamic HTML, CSS and JavaScript interface with GitHub API experiments.', 'work.repoText': 'A profile repository describing interests and the current stack.',
    'path.eyebrow': 'Movement', 'path.title': 'Not a final form. A working version.', 'path.nowLabel': 'Now', 'path.nowTitle': 'Strengthening the web base', 'path.nowText': 'Learning web development and OOP, practicing with Angular, Java and JavaScript.', 'path.nextLabel': 'Next step', 'path.nextTitle': 'More finished things', 'path.nextText': 'Build more projects where the thought behind the interface is as clear as the technology.', 'path.alwaysLabel': 'Always', 'path.alwaysTitle': 'Stay curious', 'path.alwaysText': 'Leave room for experiments, new tools and unexpected solutions.',
    'connect.eyebrow': 'Open doors', 'connect.title': 'Have an idea? Start with a link.', 'connect.text': 'The easiest way to reach me is through one of the public profiles.', 'footer.role': 'developer in progress', 'footer.privacy': 'This site uses public profile data only.'
  }
};

const languageButtons = document.querySelectorAll('.language-button');
const translatableElements = document.querySelectorAll('[data-i18n]');
const mobileMenu = document.querySelector('.mobile-nav');
const menuButton = document.querySelector('.menu-button');
const themeToggle = document.querySelector('.theme-toggle');
const themeToggleIcon = document.querySelector('.theme-toggle-icon');
const themeToggleLabel = document.querySelector('.theme-toggle-label');
let currentLanguage = 'ru';

function updateThemeControl() {
  const isDark = document.documentElement.dataset.theme === 'dark';
  themeToggleIcon.textContent = isDark ? '☀' : '☾';
  themeToggleLabel.textContent = translations[currentLanguage][isDark ? 'theme.light' : 'theme.dark'];
  themeToggle.setAttribute('aria-pressed', String(isDark));
}

function setTheme(theme) {
  const selectedTheme = theme === 'dark' ? 'dark' : 'light';
  document.documentElement.dataset.theme = selectedTheme;
  localStorage.setItem('alis-theme', selectedTheme);
  updateThemeControl();
}

function setLanguage(language) {
  currentLanguage = translations[language] ? language : 'ru';
  const dictionary = translations[currentLanguage];
  translatableElements.forEach((element) => {
    const value = dictionary[element.dataset.i18n];
    if (value) element.textContent = value;
  });
  languageButtons.forEach((button) => button.classList.toggle('is-active', button.dataset.language === currentLanguage));
  document.documentElement.lang = currentLanguage === 'kz' ? 'kk' : currentLanguage;
  document.title = 'Alis — developer / builder';
  localStorage.setItem('alis-language', currentLanguage);
  updateThemeControl();
}

languageButtons.forEach((button) => button.addEventListener('click', () => setLanguage(button.dataset.language)));
themeToggle.addEventListener('click', () => setTheme(document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'));

const projectFilters = document.querySelectorAll('.project-filter');
const projectItems = document.querySelectorAll('[data-project-category]');

projectFilters.forEach((button) => button.addEventListener('click', () => {
  const selectedFilter = button.dataset.filter;
  projectFilters.forEach((filterButton) => {
    const isSelected = filterButton === button;
    filterButton.classList.toggle('is-active', isSelected);
    filterButton.setAttribute('aria-pressed', String(isSelected));
  });
  projectItems.forEach((project) => {
    project.hidden = selectedFilter !== 'all' && project.dataset.projectCategory !== selectedFilter;
  });
}));

menuButton.addEventListener('click', () => {
  const isOpen = menuButton.getAttribute('aria-expanded') === 'true';
  menuButton.setAttribute('aria-expanded', String(!isOpen));
  mobileMenu.classList.toggle('is-open', !isOpen);
});

document.querySelectorAll('.mobile-nav a').forEach((link) => link.addEventListener('click', () => {
  menuButton.setAttribute('aria-expanded', 'false');
  mobileMenu.classList.remove('is-open');
}));

const observer = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      entry.target.classList.add('is-visible');
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.12 });

document.querySelectorAll('.reveal').forEach((element) => observer.observe(element));
document.querySelector('#current-year').textContent = String(new Date().getFullYear());
setLanguage(localStorage.getItem('alis-language') || 'ru');
setTheme(localStorage.getItem('alis-theme') || 'light');
