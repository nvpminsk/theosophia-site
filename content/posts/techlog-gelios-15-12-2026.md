---
title: "ГЕЛИОС | TechLog — Форматы работы"
date: 2026-12-15
draft: false
categories: ["Проект ГЕЛИОС"]
tags: ["techlog", "статус"]
description: "Журнал разработки и форматов контента"
---

<!-- Встроенный CSS, который переопределяет тему Stack и работает на белом фоне -->
<style>
/* --- Полный сброс темы Stack для этой страницы --- */
aside.sidebar, .sidebar, .left-sidebar, .right-sidebar,
#sidebar, [class*="sidebar"], .widget, .widget-list,
.panel > .sidebar, .side {
  display: none !important;
}
.main, .container, .content-wrap,
.panel, .panel.main, .panel-content,
.article-content, .article-header,
article, .wrapper > *,
body > .container {
  max-width: 100% !important;
  width: 100% !important;
  padding-left: 0 !important;
  padding-right: 0 !important;
  margin-left: auto !important;
  margin-right: auto !important;
  float: none !important;
  background: #ffffff !important;
  color: #1a1a1a !important;
}

/* --- Сама страница TechLog --- */
.techlog-wrap {
  max-width: 1100px;
  margin: 0 auto;
  padding: 32px 28px 40px;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
  color: #1a1a1a;
  background: #ffffff;
}

/* --- Шапка --- */
.techlog-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  flex-wrap: wrap;
  gap: 6px 16px;
  margin-bottom: 10px;
  padding-bottom: 10px;
  border-bottom: 2px solid #e5e7eb;
}
.techlog-header h1 {
  font-size: 1.5rem;
  font-weight: 700;
  margin: 0;
  color: #111;
  line-height: 1.25;
}
.techlog-header .meta {
  font-size: 0.82rem;
  color: #6b7280;
  display: flex;
  gap: 10px;
}
.techlog-header .user {
  font-size: 0.82rem;
  color: #6b7280;
  width: 100%;
  margin-top: 2px;
}

/* --- Баннер (жёлтый) --- */
.banner {
  background: #fef9e7;
  border: 2px solid #f5c542;
  border-radius: 12px;
  padding: 18px 22px;
  margin: 14px 0 22px;
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 14px;
}
@media (max-width: 700px) { .banner { grid-template-columns: 1fr; } }
.banner-col h3 {
  font-size: 0.78rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #b8860b;
  margin: 0 0 8px;
}
.banner-col ul {
  margin: 0;
  padding: 0 0 0 18px;
  font-size: 0.82rem;
  line-height: 1.55;
  color: #333;
}
.banner-col li { margin-bottom: 4px; }

/* --- Сетка 3×2 --- */
.grid6 {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 14px;
  margin-bottom: 18px;
}
@media (max-width: 900px) { .grid6 { grid-template-columns: 1fr 1fr; } }
@media (max-width: 550px) { .grid6 { grid-template-columns: 1fr; } }

/* --- Карточка блока --- */
.block-card {
  background: #f9fafb;
  border: 2px solid #d1d5db;
  border-radius: 12px;
  padding: 16px 18px 14px;
  height: 420px;
  display: flex;
  flex-direction: column;
  transition: box-shadow 0.15s;
}
.block-card:hover {
  box-shadow: 0 2px 12px rgba(0,0,0,0.08);
  border-color: #9ca3af;
}

/* --- Заголовок карточки --- */
.block-card .card-title {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
  padding-bottom: 8px;
  border-bottom: 2px solid #e5e7eb;
  flex-shrink: 0;
}
.block-card .card-title .name {
  font-size: 1rem;
  font-weight: 700;
  color: #111;
}
.block-card .badge {
  font-size: 0.68rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  padding: 2px 10px;
  border-radius: 20px;
  flex-shrink: 0;
}
.badge.work   { background: #fef3c7; color: #92400e; }
.badge.done   { background: #d1fae5; color: #065f46; }
.badge.wait   { background: #ffedd5; color: #9a3412; }
.badge.plan   { background: #dbeafe; color: #1e40af; }
.badge.idle   { background: #f3f4f6; color: #6b7280; }

/* --- Скроллируемая область --- */
.block-card .scroll-area {
  flex: 1;
  overflow-y: auto;
  min-height: 0;
  font-size: 0.85rem;
  line-height: 1.55;
  color: #333;
  padding-right: 6px;
  margin-bottom: 4px;
}
.block-card .scroll-area::-webkit-scrollbar { width: 4px; }
.block-card .scroll-area::-webkit-scrollbar-track { background: #f3f4f6; border-radius: 4px; }
.block-card .scroll-area::-webkit-scrollbar-thumb { background: #d1d5db; border-radius: 4px; }

/* --- Запись внутри карточки --- */
.block-card .entry {
  margin-bottom: 7px;
  padding: 5px 8px;
  background: #ffffff;
  border: 1px solid #e5e7eb;
  border-radius: 6px;
}
.block-card .entry .date {
  font-weight: 700;
  color: #b8860b;
  font-size: 0.8rem;
}
.block-card .entry .what {
  font-size: 0.82rem;
  color: #333;
  line-height: 1.45;
}
.block-card .empty {
  color: #9ca3af;
  font-style: italic;
  font-size: 0.82rem;
  padding: 8px;
  text-align: center;
  margin-top: 20px;
}

/* --- Строка «Дальше» --- */
.block-card .next {
  flex-shrink: 0;
  margin-top: 8px;
  padding-top: 8px;
  border-top: 2px solid #e5e7eb;
  font-size: 0.82rem;
  font-weight: 600;
  color: #111;
}
.block-card .next::before {
  content: "→ ";
  color: #b8860b;
  font-weight: 700;
}

/* --- Быстрый доступ --- */
.quick-links {
  margin-top: 10px;
  padding: 14px 16px;
  background: #f9fafb;
  border: 2px solid #e5e7eb;
  border-radius: 12px;
  display: flex;
  flex-wrap: wrap;
  gap: 6px 18px;
  font-size: 0.82rem;
}
.quick-links strong { color: #111; font-weight: 700; }
.quick-links a {
  color: #2563eb;
  text-decoration: none;
  font-weight: 600;
}
.quick-links a:hover { text-decoration: underline; }
.quick-links span { color: #6b7280; }

/* --- Футер --- */
.techlog-footer {
  margin-top: 12px;
  font-size: 0.75rem;
  color: #9ca3af;
  text-align: center;
}
</style>

<div class="techlog-wrap">

<div class="techlog-header">
  <div>
    <h1>← ГЕЛИОС | TechLog — Форматы работы</h1>
    <div class="meta">
      <span>📅 15.12.2026</span>
      <span>⏱ Обновлено: 15 декабря 2026, 23:45</span>
    </div>
    <div class="user">Журнал разработки и форматов контента • Николай Панчишин</div>
  </div>
</div>

<!-------------------------- БАННЕР ------------------------->
<div class="banner">
  <div class="banner-col">
    <h3>✅ Сделано за день</h3>
    <ul>
      <li>Создана полная иерархия подразделов для 8 категорий (48 папок)</li>
      <li>Кастомный шаблон «Наука» с героем и 10 подразделами</li>
      <li>«Физика Кармы» — самостоятельный раздел (4 слоя)</li>
      <li>Навигатор: сетка 4 колонки, 8 разделов, поиск</li>
      <li>Обложка: древо Ашваттха, эмблема, акростих</li>
    </ul>
  </div>
  <div class="banner-col">
    <h3>💡 Основные заделы</h3>
    <ul>
      <li>12 MP3 готовы к загрузке на Internet Archive</li>
      <li>copy_to_site.py работает (маркировка «=»)</li>
      <li>FFmpeg-пайплайн: 1 картинка + аудио → MP4</li>
      <li>NotebookLM выбран для озвучки статей</li>
    </ul>
  </div>
  <div class="banner-col">
    <h3>🚀 Задачи на будущее</h3>
    <ul>
      <li>Обойти 503 Slow Down на Internet Archive</li>
      <li>Кастомные шаблоны для остальных 7 разделов</li>
      <li>Полнотекстовый поиск (Lunr.js)</li>
      <li>Страница /radio/ с плеером</li>
      <li>Домен theosophia.ru</li>
    </ul>
  </div>
</div>

<!-------------------------- СЕТКА 3×2 ------------------------->
<div class="grid6">

<!-- 01. Картинки -->
<div class="block-card">
  <div class="card-title">
    <span class="name">🖼️ 01. Картинки</span>
    <span class="badge idle">ОЖИДАНИЕ</span>
  </div>
  <div class="scroll-area">
    <div class="empty">Пока задач нет. Все фоновые изображения и схемы подготовлены.</div>
  </div>
  <div class="next"></div>
</div>

<!-- 02. Информация и структура -->
<div class="block-card">
  <div class="card-title">
    <span class="name">📄 02. Информация и структура</span>
    <span class="badge work">В РАБОТЕ</span>
  </div>
  <div class="scroll-area">
    <div class="entry">
      <span class="date">15.12.2026</span>
      <span class="what"> • Настроен copy_to_site.py, фильтрация Obsidian по метке «=»</span>
    </div>
    <div class="entry">
      <span class="date">14.12.2026</span>
      <span class="what"> • Очищены дублирующие файлы и старые копии папок. Фабрика смыслов структурирована</span>
    </div>
    <div class="entry">
      <span class="date">13.12.2026</span>
      <span class="what"> • Фабрика смыслов: метаданные, метки (=, !, #), сквозная нумерация</span>
    </div>
  </div>
  <div class="next">Массовое тестирование парсинга метаданных</div>
</div>

<!-- 03. PDF и PowerPoint -->
<div class="block-card">
  <div class="card-title">
    <span class="name">📊 03. PDF и PowerPoint</span>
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
  <div class="card-title">
    <span class="name">🎙️ 04. Аудио</span>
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
      <span class="what"> • NotebookLM выбран как TTS. Написан скилл озвучки</span>
    </div>
    <div class="entry">
      <span class="date">12.12.2026</span>
      <span class="what"> • 9 файлов загружены на IA. Скрипты конвертации</span>
    </div>
  </div>
  <div class="next">Обойти 503 Slow Down на IA. Запуск /radio/</div>
</div>

<!-- 05. Видео -->
<div class="block-card">
  <div class="card-title">
    <span class="name">🎥 05. Видео</span>
    <span class="badge done">ГОТОВО</span>
  </div>
  <div class="scroll-area">
    <div class="entry">
      <span class="date">15.12.2026</span>
      <span class="what"> • FFmpeg-пайплайн: 1 картинка + аудио → MP4 1080p. Оптимизирован</span>
    </div>
    <div class="entry">
      <span class="date">13.12.2026</span>
      <span class="what"> • Подготовлены материалы для YouTube. Скилл написан</span>
    </div>
    <div class="entry">
      <span class="date">12.12.2026</span>
      <span class="what"> • GIF забракован (1000 МБ). JPG/PNG + zoom, 30-80 МБ</span>
    </div>
  </div>
  <div class="next">Видеоплееры в карточках разделов. YouTube API</div>
</div>

<!-- 06. Сайт -->
<div class="block-card">
  <div class="card-title">
    <span class="name">🌐 06. Сайт</span>
    <span class="badge work">В РАБОТЕ</span>
  </div>
  <div class="scroll-area">
    <div class="entry">
      <span class="date">15.12.2026</span>
      <span class="what"> • 🔥 Обновлён раздел «Наука»: кастомный шаблон, фон с формулами, 10 подразделов</span>
    </div>
    <div class="entry">
      <span class="date">15.12.2026</span>
      <span class="what"> • «Физика Кармы» — отдельный раздел (4 слоя)</span>
    </div>
    <div class="entry">
      <span class="date">15.12.2026</span>
      <span class="what"> • Навигатор: 4 колонки, 8 разделов, поиск</span>
    </div>
    <div class="entry">
      <span class="date">15.12.2026</span>
      <span class="what"> • Обложка: древо Ашваттха, эмблема, акростих, 8 карточек</span>
    </div>
    <div class="entry">
      <span class="date">14.12.2026</span>
      <span class="what"> • Адаптивный макет, CI/CD настроен</span>
    </div>
    <div class="entry">
      <span class="date">13.12.2026</span>
      <span class="what"> • Hugo + GitHub Pages, тема Stack, 8 разделов</span>
    </div>
  </div>
  <div class="next">Кастомные шаблоны для остальных разделов. Поиск. Домен</div>
</div>

</div>

<!-------------------------- БЫСТРЫЙ ДОСТУП ------------------------->
<div class="quick-links">
  <strong>⚡ БЫСТРЫЙ ДОСТУП:</strong>
  <a href="https://github.com/nvpminsk/theosophia-site" target="_blank">🐙 Репозиторий GitHub</a>
  <a href="https://nvpminsk.github.io/theosophia-site/" target="_blank">🌍 Live-версия</a>
  <a href="https://nvpminsk.github.io/theosophia-site/navigator/" target="_blank">📖 Навигатор</a>
  <span>📁 Чаты: w_История чатов в ChatBox/</span>
  <span>📓 Obsidian: 10_md. Техническая работа над проектом ГЕЛИОС</span>
</div>

<div class="techlog-footer">
  © 2026 ГЕЛИОС • TechLog — Форматы работы • Николай Панчишин
</div>

</div>