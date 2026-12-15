---
title: "ГЕЛИОС | TechLog — Форматы работы"
date: 2026-12-15
draft: false
categories: ["Проект ГЕЛИОС"]
tags: ["techlog", "статус"]
description: "Журнал разработки и форматов контента"
---

<style>
/* --- Сброс и базовые переменные --- */
/* --- Убираем сайдбар и растягиваем на всю ширину --- */
aside.sidebar, .sidebar, .left-sidebar, .right-sidebar,
#sidebar, [class*="sidebar"] {
  display: none !important;
}
.main, .container, .content-wrap,
.panel, .panel.main,
.panel-content, .article-content {
  max-width: 100% !important;
  width: 100% !important;
}
body > .wrapper,
body > .container.main,
.panel.main {
  max-width: 100% !important;
  padding: 0 24px !important;
}

:root {
  --accent: #F5C542;
  --accent-bg: rgba(245,197,66,0.12);
  --card-bg: rgba(255,255,255,0.06);
  --card-hover: rgba(255,255,255,0.1);
  --text: #e0e0e0;
  --text-dim: #999;
  --border: rgba(255,255,255,0.1);
  --radius: 14px;
  --card-height: 380px;
}

/* --- Шапка --- */
.techlog-header {
  display: flex; justify-content: space-between; align-items: flex-end;
  flex-wrap: wrap; gap: 8px 20px; margin-bottom: 6px;
}
.techlog-header h1 {
  font-size: 1.6rem; margin: 0; line-height: 1.2;
}
.techlog-header .meta {
  display: flex; gap: 12px; flex-wrap: wrap;
  font-size: 0.8rem; color: var(--text-dim);
}
.techlog-header .meta span { white-space: nowrap; }
.techlog-header .user { font-size: 0.78rem; color: var(--text-dim); margin-top: 4px; }

/* --- Сводный баннер (жёлтый) --- */
.banner {
  background: var(--accent-bg); border: 1px solid var(--accent);
  border-radius: var(--radius); padding: 16px 20px; margin: 14px 0 20px;
  display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 16px;
}
@media (max-width: 700px) { .banner { grid-template-columns: 1fr; } }
.banner h3 {
  font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.06em;
  color: var(--accent); margin: 0 0 8px; font-weight: 600;
}
.banner ul { margin: 0; padding: 0 0 0 16px; font-size: 0.82rem; line-height: 1.5; color: var(--text); }
.banner li { margin-bottom: 4px; }

/* --- Сетка 3×2 --- */
.grid6 {
  display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 12px;
  margin: 16px 0;
}
@media (max-width: 900px) { .grid6 { grid-template-columns: 1fr 1fr; } }
@media (max-width: 550px) { .grid6 { grid-template-columns: 1fr; } }

/* --- Карточка блока --- */
.block-card {
  background: var(--card-bg); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 14px 16px;
  height: var(--card-height);
  display: flex; flex-direction: column;
  transition: background 0.2s;
}
.block-card:hover { background: var(--card-hover); }
.block-card .title {
  display: flex; justify-content: space-between; align-items: center;
  margin-bottom: 8px; flex-shrink: 0;
}
.block-card .title span:first-child {
  font-weight: 700; font-size: 0.9rem;
}
.block-card .badge {
  font-size: 0.62rem; text-transform: uppercase; letter-spacing: 0.05em;
  padding: 2px 8px; border-radius: 20px; background: rgba(255,255,255,0.08);
  color: var(--text-dim); font-weight: 600;
}
.block-card .badge.work { background: rgba(245,197,66,0.2); color: var(--accent); }
.block-card .badge.done { background: rgba(76,175,80,0.18); color: #81C784; }
.block-card .badge.wait { background: rgba(255,152,0,0.15); color: #FFB74D; }
.block-card .badge.plan { background: rgba(100,181,246,0.12); color: #90CAF9; }
.block-card .scroll-area {
  flex: 1; overflow-y: auto; min-height: 0;
  font-size: 0.78rem; line-height: 1.45; color: var(--text);
  padding-right: 4px;
}
.block-card .scroll-area::-webkit-scrollbar { width: 3px; }
.block-card .scroll-area::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.15); border-radius: 4px; }
.block-card .entry { margin-bottom: 6px; }
.block-card .entry .date { color: var(--accent); font-weight: 600; }
.block-card .entry .what { color: var(--text); }
.block-card .next {
  flex-shrink: 0; margin-top: 8px; padding-top: 8px;
  border-top: 1px solid var(--border);
  font-size: 0.78rem; font-weight: 600;
}
.block-card .next::before { content: "→ "; color: var(--accent); }
.block-card .empty {
  color: var(--text-dim); font-style: italic; font-size: 0.78rem;
  margin-top: 8px;
}

/* --- Быстрый доступ (footer) --- */
.quick-links {
  margin-top: 18px; padding-top: 12px;
  border-top: 1px solid var(--border);
  display: flex; flex-wrap: wrap; gap: 8px 14px;
  font-size: 0.78rem;
}
.quick-links a { color: var(--accent); text-decoration: none; }
.quick-links a:hover { text-decoration: underline; }
.techlog-footer {
  margin-top: 14px; font-size: 0.72rem; color: var(--text-dim);
}
</style>

<div class="techlog-header">
  <div>
    <h1>← ГЕЛИОС | TechLog — Форматы работы</h1>
    <div class="meta">
      <span>📅 15.12.2026</span>
      <span>⏱ Обновлено: 15 декабря 2026, 23:45</span>
    </div>
    <div class="user">Журнал разработки и форматов контента</div>
  </div>
</div>

<!----------------------------------------------------------->
<!---------------------- СВОДНЫЙ БАННЕР ---------------------->
<!----------------------------------------------------------->
<div class="banner">
  <div>
    <h3>✅ Сделано за день</h3>
    <ul>
      <li>Создана полная иерархия подразделов для 8 категорий (48 папок)</li>
      <li>Собран кастомный шаблон раздела «Наука» с героем и 10 подразделами</li>
      <li>«Физика Кармы» выделена как самостоятельный раздел (4 слоя)</li>
      <li>Навигатор переработан: сетка 4 колонки, 8 разделов, поиск</li>
      <li>Обложка: золотое древо Ашваттха, эмблема, акростих</li>
    </ul>
  </div>
  <div>
    <h3>💡 Основные заделы</h3>
    <ul>
      <li>12 MP3 готовы к загрузке на Internet Archive для Радио ГЕЛИОС</li>
      <li>copy_to_site.py настроен — маркировка «=» публикует на сайт</li>
      <li>FFmpeg-пайплайн для видео работает (1 картинка + аудио → MP4)</li>
      <li>NotebookLM выбран для озвучки статей</li>
    </ul>
  </div>
  <div>
    <h3>🚀 Задачи на будущее</h3>
    <ul>
      <li>Обойти блокировку Internet Archive (503 Slow Down)</li>
      <li>Кастомные шаблоны для остальных 7 разделов (как у Науки)</li>
      <li>Полнотекстовый поиск (Hugo JSON + Lunr.js)</li>
      <li>Страница /radio/ с плеером</li>
      <li>Привязка домена theosophia.ru</li>
    </ul>
  </div>
</div>

<!----------------------------------------------------------->
<!----------------------- СЕТКА 3×2 -------------------------->
<!----------------------------------------------------------->
<div class="grid6">

<!-- 01. Картинки -->
<div class="block-card">
  <div class="title">
    <span>🖼️ 01. Картинки</span>
    <span class="badge">ОЖИДАНИЕ</span>
  </div>
  <div class="scroll-area">
    <div class="empty">Пока задач нет • Все фоновые изображения и схемы на сегодня подготовлены</div>
  </div>
  <div class="next"></div>
</div>

<!-- 02. Информация и структура -->
<div class="block-card">
  <div class="title">
    <span>📄 02. Информация и структура</span>
    <span class="badge work">В РАБОТЕ</span>
  </div>
  <div class="scroll-area">
    <div class="entry">
      <span class="date">15.12.2026</span>
      <span class="what"> • Настроен copy_to_site.py, фильтрация Obsidian по метке «=»</span>
    </div>
    <div class="entry">
      <span class="date">14.12.2026</span>
      <span class="what"> • Очищены дублирующие файлы и старые копии папок. Фабрика смыслов — структурирована</span>
    </div>
    <div class="entry">
      <span class="date">13.12.2026</span>
      <span class="what"> • Разработана Фабрика смыслов: метаданные, метки (=, !, #), сквозная нумерация</span>
    </div>
  </div>
  <div class="next">Массовое тестирование парсинга метаданных</div>
</div>

<!-- 03. PDF и PowerPoint презентации -->
<div class="block-card">
  <div class="title">
    <span>📊 03. PDF и PowerPoint</span>
    <span class="badge plan">ПЛАН</span>
  </div>
  <div class="scroll-area">
    <div class="entry">
      <span class="date">15.12.2026</span>
      <span class="what"> • Размечены концептуальные схемы для презентаций</span>
    </div>
    <div class="entry">
      <span class="date">14.12.2026</span>
      <span class="what"> • Выявлены ключевые слайды по «Физике Кармы»</span>
    </div>
  </div>
  <div class="next">Экспорт базовых PPTX-слайдов в статику сайта</div>
</div>

<!-- 04. Аудио -->
<div class="block-card">
  <div class="title">
    <span>🎙️ 04. Аудио</span>
    <span class="badge wait">ЖДЁМ</span>
  </div>
  <div class="scroll-area">
    <div class="entry">
      <span class="date">15.12.2026</span>
      <span class="what"> • NotebookLM сгенерировал введения для разделов</span>
    </div>
    <div class="entry">
      <span class="date">14.12.2026</span>
      <span class="what"> • 12 MP3 готовы к загрузке на Internet Archive</span>
    </div>
    <div class="entry">
      <span class="date">13.12.2026</span>
      <span class="what"> • Выбран NotebookLM как основной TTS-инструмент. Написан скилл озвучки</span>
    </div>
    <div class="entry">
      <span class="date">12.12.2026</span>
      <span class="what"> • 9 файлов загружены на IA. Написаны скрипты конвертации и загрузки</span>
    </div>
  </div>
  <div class="next">Преодолеть 503 Slow Down на Internet Archive; запуск /radio/</div>
</div>

<!-- 05. Видео -->
<div class="block-card">
  <div class="title">
    <span>🎥 05. Видео</span>
    <span class="badge done">ГОТОВО</span>
  </div>
  <div class="scroll-area">
    <div class="entry">
      <span class="date">15.12.2026</span>
      <span class="what"> • FFmpeg-пайплайн оптимизирован: 1 картинка + аудио → MP4 1080p</span>
    </div>
    <div class="entry">
      <span class="date">13.12.2026</span>
      <span class="what"> • Подготовлены видеоматериалы для YouTube-раздела. Скилл написан</span>
    </div>
    <div class="entry">
      <span class="date">12.12.2026</span>
      <span class="what"> • GIF забракован (1000 МБ). Фикс: JPG/PNG + zoom, 30-80 МБ за 17 мин</span>
    </div>
  </div>
  <div class="next">Привязка видеоплееров в карточках разделов. YouTube API</div>
</div>

<!-- 06. Сайт -->
<div class="block-card">
  <div class="title">
    <span>🌐 06. Сайт</span>
    <span class="badge work">В РАБОТЕ</span>
  </div>
  <div class="scroll-area">
    <div class="entry">
      <span class="date">15.12.2026</span>
      <span class="what"> • 🔥 Обновлён раздел «Наука»: кастомный шаблон, фон с формулами, 10 подразделов</span>
    </div>
    <div class="entry">
      <span class="date">15.12.2026</span>
      <span class="what"> • Вынесена «Физика Кармы» как отдельный раздел (4 слоя)</span>
    </div>
    <div class="entry">
      <span class="date">15.12.2026</span>
      <span class="what"> • Навигатор переработан: сетка 4 колонки, 8 разделов, поиск, «Последние материалы»</span>
    </div>
    <div class="entry">
      <span class="date">15.12.2026</span>
      <span class="what"> • Обложка: древо Ашваттха, эмблема, акростих, 8 карточек 4×2</span>
    </div>
    <div class="entry">
      <span class="date">14.12.2026</span>
      <span class="what"> • Адаптивный макет навигатора и обложки. Настроен CI/CD</span>
    </div>
    <div class="entry">
      <span class="date">13.12.2026</span>
      <span class="what"> • Создан Hugo-сайт на GitHub Pages, тема Stack, 8 разделов</span>
    </div>
  </div>
  <div class="next">Кастомные шаблоны для остальных разделов. Поиск. Домен theosophia.ru</div>
</div>

</div>

<!----------------------------------------------------------->
<!---------------------- БЫСТРЫЙ ДОСТУП ----------------------->
<!----------------------------------------------------------->
<div class="quick-links">
  ⚡ <strong>БЫСТРЫЙ ДОСТУП:</strong>
  <a href="https://github.com/nvpminsk/theosophia-site" target="_blank">🐙 Репозиторий GitHub</a>
  <a href="https://nvpminsk.github.io/theosophia-site/" target="_blank">🌍 Live-версия (GitHub Pages)</a>
  <a href="https://nvpminsk.github.io/theosophia-site/navigator/" target="_blank">📖 Навигатор</a>
  <span>📁 Папка чатов: w_История чатов в ChatBox/</span>
  <span>📓 Obsidian: 10_md. Техническая работа над проектом ГЕЛИОС</span>
</div>

<div class="techlog-footer">
  © 2026 ГЕЛИОС • TechLog — Форматы работы • Николай Панчишин • Hugo &amp; GitHub Pages
</div>