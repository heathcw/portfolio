// Keep the game unloaded until someone chooses to play it.
document.querySelectorAll('[data-open-dialog]').forEach((link) => {
  const dialog = document.getElementById(link.dataset.openDialog);
  if (!dialog || typeof dialog.showModal !== 'function') return;

  link.addEventListener('click', (event) => {
    event.preventDefault();
    const game = dialog.querySelector('iframe');
    if (game) game.src = game.dataset.src;
    dialog.showModal();
  });
});

document.querySelectorAll('.project-dialog').forEach((dialog) => {
  dialog.querySelector('.dialog-close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('close', () => {
    const video = dialog.querySelector('video');
    const game = dialog.querySelector('iframe');
    if (video) video.pause();
    if (game) game.removeAttribute('src');
  });
});
