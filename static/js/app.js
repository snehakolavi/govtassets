const track = document.getElementById('track');

function move(dir) {
  if (track) {
    track.scrollBy({ left: dir * 260, behavior: 'smooth' });
  }
}

function choose(el) {
  document.querySelectorAll('.role').forEach((x) => x.classList.remove('active'));
  el.classList.add('active');

  const panel = document.getElementById('login');
  const title = document.getElementById('loginTitle');
  const roleInput = document.getElementById('roleInput');
  const roleName = el.dataset.role;

  if (title) title.textContent = roleName + ' Login';
  if (roleInput) roleInput.value = roleName;

  if (panel) {
    panel.classList.add('show');
    panel.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }
}
