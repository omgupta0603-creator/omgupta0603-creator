// Mobile menu
const nav = document.getElementById('nav');
if (nav) {
  const toggle = nav.querySelector('.menu');
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', String(open));
  });
}

// Sticky audit bar: closing it keeps it hidden for this visitor
const sticky = document.getElementById('sticky');
if (sticky) {
  let closed = false;
  try { closed = localStorage.getItem('previewStickyClosed') === '1'; } catch (e) { /* storage blocked */ }
  if (closed) sticky.hidden = true;
  else document.body.classList.add('has-sticky');
  sticky.querySelector('.x').addEventListener('click', () => {
    sticky.hidden = true;
    document.body.classList.remove('has-sticky');
    try { localStorage.setItem('previewStickyClosed', '1'); } catch (e) { /* storage blocked */ }
  });
}

// Screenshot viewer for result cards
const viewer = document.getElementById('viewer');
if (viewer && typeof viewer.showModal === 'function') {
  const img = viewer.querySelector('img');
  const cap = viewer.querySelector('p');
  document.querySelectorAll('[data-view]').forEach((a) => {
    a.addEventListener('click', (e) => {
      e.preventDefault();
      const thumb = a.querySelector('img');
      img.src = a.getAttribute('href');
      img.alt = thumb ? thumb.alt : '';
      cap.textContent = thumb ? thumb.alt : '';
      viewer.showModal();
    });
  });
  viewer.querySelector('button').addEventListener('click', () => viewer.close());
  viewer.addEventListener('click', (e) => { if (e.target === viewer) viewer.close(); });
}

// Contact form: opens the visitor's email app with the message filled in
const form = document.getElementById('contact-form');
if (form) {
  const subject = new URLSearchParams(location.search).get('subject');
  if (subject) form.subject.value = subject.slice(0, 120);
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const note = form.querySelector('.note');
    if (!form.checkValidity()) {
      form.reportValidity();
      note.textContent = 'Fill in your name, email, subject and message.';
      return;
    }
    const d = new FormData(form);
    const topics = d.getAll('topic');
    const body = [d.get('message'), '', topics.length ? 'Help with: ' + topics.join(', ') : '', d.get('name') + ' (' + d.get('email') + ')']
      .filter((line, k) => line !== '' || k === 1).join('\n');
    location.href = 'mailto:omgupta0603@gmail.com?subject=' + encodeURIComponent(d.get('subject')) + '&body=' + encodeURIComponent(body);
    note.textContent = 'Opening your email app. If nothing opens, write to omgupta0603@gmail.com.';
  });
}
