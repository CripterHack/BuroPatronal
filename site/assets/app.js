// SPDX-License-Identifier: GPL-2.0-only
const categoryLabels = {
  salarios: 'Salarios', jornada: 'Jornada laboral', prestaciones: 'Prestaciones',
  discriminacion: 'Discriminación', seguridad: 'Seguridad y salud',
  contratacion: 'Contratación', otros: 'Otros',
};
const statusLabels = { reportado: 'Reportado', documentado: 'Documentado', resolucion: 'Con resolución' };
const form = document.querySelector('#filters');
const query = document.querySelector('#query');
const state = document.querySelector('#state');
const category = document.querySelector('#category');
const results = document.querySelector('#results');
const count = document.querySelector('#result-count');
let reports = [];
let loadState = 'loading';

const normalize = (value) => String(value).normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLocaleLowerCase('es-MX');

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function safeLink(title, href) {
  const link = element('a', title);
  try {
    const url = new URL(href);
    if (url.protocol === 'https:' && !url.username && !url.password) link.href = url.href;
  } catch { /* A malformed source stays plain text. CI rejects it before publishing. */ }
  return link;
}

function emptyState(title, text, error = false) {
  const box = element('div', undefined, `empty-state${error ? ' error' : ''}`);
  box.append(element('h3', title), element('p', text));
  results.replaceChildren(box);
}

function renderReport(report) {
  const article = element('article', undefined, 'report');
  article.append(element('h3', report.company));
  article.append(element('p', `${report.state} · ${categoryLabels[report.category]} · ${statusLabels[report.status]}`, 'report-meta'));
  article.append(element('p', report.summary));
  article.append(element('p', `Publicado: ${report.published_at} · Actualizado: ${report.updated_at} · ${report.id}`, 'report-meta'));
  article.append(element('p', 'Fuentes públicas:'));
  const sources = element('ul');
  for (const source of report.sources) {
    const item = element('li');
    item.append(safeLink(source.title, source.url), document.createTextNode(` (${source.published_at})`));
    sources.append(item);
  }
  article.append(sources);
  if (report.response) {
    const response = element('div', undefined, 'response');
    response.append(element('p', `Respuesta de la empresa: ${report.response.summary}`));
    response.append(safeLink(`Consultar respuesta (${report.response.published_at})`, report.response.url));
    article.append(response);
  }
  return article;
}

function render() {
  if (loadState === 'loading') return;
  if (loadState === 'error') {
    count.textContent = 'Error al cargar el catálogo.';
    emptyState('No pudimos cargar los reportes.', 'Revisa tu conexión y vuelve a cargar la página. Este error no significa que el catálogo esté vacío.', true);
    return;
  }
  const words = normalize(query.value.trim()).split(/\s+/).filter(Boolean);
  const filtered = reports.filter((report) => {
    const text = normalize(`${report.company} ${report.summary}`);
    return words.every((word) => text.includes(word)) && (!state.value || report.state === state.value) && (!category.value || report.category === category.value);
  });
  if (!reports.length) {
    count.textContent = '';
    emptyState('Aún no hay reportes publicados.', 'Estamos preparando el proceso de revisión antes de incorporar casos reales.');
  } else if (!filtered.length) {
    count.textContent = '0 reportes encontrados.';
    emptyState('No hay resultados para estos filtros.', 'Prueba otra palabra o limpia los filtros. La ausencia de reportes no acredita buenas prácticas.');
  } else {
    count.textContent = `${filtered.length} ${filtered.length === 1 ? 'reporte encontrado' : 'reportes encontrados'}.`;
    results.replaceChildren(...filtered.map(renderReport));
  }
}

async function load() {
  count.textContent = 'Cargando catálogo…';
  results.setAttribute('aria-busy', 'true');
  try {
    const responses = await Promise.all([
      fetch(new URL('../data/reports.json', import.meta.url)),
      fetch(new URL('../data/reports.schema.json', import.meta.url)),
    ]);
    if (responses.some((response) => !response.ok)) throw new Error('HTTP error');
    const [data, schema] = await Promise.all(responses.map((response) => response.json()));
    if (data.schema_version !== 1 || !Array.isArray(data.reports)) throw new Error('Unsupported data');
    const properties = schema.properties.reports.items.properties;
    for (const value of properties.state.enum) state.add(new Option(value, value));
    for (const value of properties.category.enum) category.add(new Option(categoryLabels[value], value));
    reports = data.reports;
    loadState = 'ready';
    render();
  } catch {
    loadState = 'error';
    render();
  } finally {
    results.setAttribute('aria-busy', 'false');
  }
}

form.addEventListener('submit', (event) => event.preventDefault());
form.addEventListener('input', render);
form.addEventListener('reset', () => {
  query.value = '';
  state.value = '';
  category.value = '';
  render();
});
load();
