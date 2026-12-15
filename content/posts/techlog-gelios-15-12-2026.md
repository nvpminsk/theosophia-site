---
title: "ГЕЛИОС | TechLog — Форматы работы"
date: 2026-12-15
draft: false
categories: ["Проект ГЕЛИОС"]
tags: ["techlog", "статус"]
description: "Журнал разработки и форматов контента"
---

<style>
/* --- Полный сброс темы Stack --- */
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

/* --- Обёртка --- */
.techlog-wrap {
  max-width: 1200px;
  margin: 0 auto;
  padding: 40px 36px 50px;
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
  padding-bottom: 12px;
  border-bottom: 3px solid #d1d5db;
}
.techlog-header h1 {
  font-size: 2.6rem;
  font-weight: 800;
  margin: 0;
  color: #111;
  line-height: 1.2;
}
.techlog-header .meta {
  font-size: 1.2rem;
  color: #6b7280;
  display: flex;
  gap: 16px;
}
.techlog-header .user {
  font-size: 1.2rem;
  color: #6b7280;
  width: 100%;
  margin-top: 4px;
}

/* --- Баннер --- */
.banner {
  background: #fef9e7;
  border: 3px solid #f5c542;
  border-radius: 14px;
  padding: 22px 26px;
  margin: 16px 0 26px;
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 18px;
}
@media (max-width: 700px) { .banner { grid-template-columns: 1fr; } }
.banner-col h3 {
  font-size: 1.3rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: #b8860b;
  margin: 0 0 10px;
}
.banner-col ul {
  margin: 0;
  padding: 0 0 0 26px;
  font-size: 1.2rem;
  line-height: 1.6;
  color: #333;
}
.banner-col li { margin-bottom: 6px; }

/* --- Сетка 3×2 --- */
.grid6 {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 18px;
  margin-bottom: 22px;
}
@media (max-width: 900px) { .grid6 { grid-template-columns: 1fr 1fr; } }
@media (max-width: 550px) { .grid6 { grid-template-columns: 1fr; } }

/* --- Карточка --- */
.block-card {
  background: #f9fafb;
  border: 3px solid #d1d5db;
  border-radius: 14px;
  padding: 20px 22px 16px;
  height: 600px;
  display: flex;
  flex-direction: column;
  transition: box-shadow 0.15s;
}
.block-card:hover {
  box-shadow: 0 3px 16px rgba(0,0,0,0.1);
  border-color: #9ca3af;
}

/* --- Заголовок карточки --- */
.block-card .card-title {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
  padding-bottom: 10px;
  border-bottom: 3px solid #d1d5db;
  flex-shrink: 0;
}
.block-card .card-title .name {
  font-size: 1.8rem;
  font-weight: 800;
  color: #111;
}
.block-card .badge {
  font-size: 0.9rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  padding: 4px 14px;
  border-radius: 20px;
  flex-shrink: 0;
}
.badge.work   { background: #fef3c7; color: #92400e; }
.badge.done   { background: #d1fae5; color: #065f46; }
.badge.wait   { background: #ffedd5; color: #9a3412; }
.badge.plan   { background: #dbeafe; color: #1e40af; }
.badge.idle   { background: #f3f4f6; color: #6b7280; }

/* --- Скролл-область --- */
.block-card .scroll-area {
  flex: 1;
  overflow-y: auto;
  min-height: 0;
  font-size: 1.2rem;
  line-height: 1.6;
  color: #333;
  padding-right: 8px;
  margin-bottom: 6px;
}
.block-card .scroll-area::-webkit-scrollbar { width: 8px; }
.block-card .scroll-area::-webkit-scrollbar-track { background: #e5e7eb; border-radius: 6px; }
.block-card .scroll-area::-webkit-scrollbar-thumb { background: #9ca3af; border-radius: 6px; }

/* --- Запись --- */
.block-card .entry {
  margin-bottom: 8px;
  padding: 8px 12px;
  background: #ffffff;
  border: 2px solid #e5e7eb;
  border-radius: 8px;
}
.block-card .entry .date {
  font-weight: 800;
  color: #b8860b;
  font-size: 1.1rem;
}
.block-card .entry .what {
  font-size: 1.1rem;
  color: #333;
  line-height: 1.5;
}
.block-card .empty {
  color: #9ca3af;
  font-style: italic;
  font-size: 1.3rem;
  padding: 20px;
  text-align: center;
  margin-top: 60px;
}

/* --- Дальше --- */
.block-card .next {
  flex-shrink: 0;
  margin-top: 10px;
  padding-top: 10px;
  border-top: 3px solid #d1d5db;
  font-size: 1.2rem;
  font-weight: 700;
  color: #111;
}
.block-card .next::before {
  content: "→ ";
  color: #b8860b;
  font-weight: 800;
}

/* --- Быстрый доступ --- */
.quick-links {
  margin-top: 18px;
  padding: 20px 24px;
  background: #f9fafb;
  border: 3px solid #d1d5db;
  border-radius: 14px;
  display: flex;
  flex-wrap: wrap;
  gap: 8px 24px;
  font-size: 1.1rem;
}
.quick-links strong { color: #111; font-weight: 800; }
.quick-links a { color: #2563eb; text-decoration: none; font-weight: 600; }
.quick-links a:hover { text-decoration: underline; }
.quick-links span { color: #6b7280; }

/* --- Футер --- */
.techlog-footer {
  margin-top: 20px;
  font-size: 1rem;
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

<!---------------------- БАННЕР ---------------------->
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

<!---------------------- СЕТКА 3×2 ---------------------->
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

<!---------------------- БЫСТРЫЙ ДОСТУП ---------------------->
<div class="quick-links">
  <strong>⚡ БЫСТРЫЙ ДОСТУП:</strong>
  <a href="https://github.com/nvpminsk/theosophia-site" target="_blank">🐙 Репозиторий GitHub</a>
  <a href="https://nvpminsk.github.io/theosophia-site/" target="_blank">🌍 Live-версия</a>
  <a href="https://nvpminsk.github.io/theosophia-site/navigator/" target="_blank">📖 Навигатор</a>
  <span>📁 Чаты: w_История чатов в ChatBox/</span>
  <span>📓 Obsidian: 10_md. Техническая работа</span>
</div>

<div class="techlog-footer">
  © 2026 ГЕЛИОС • TechLog — Форматы работы • Николай Панчишин
</div>

</div>