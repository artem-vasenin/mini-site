document.querySelectorAll('.del-btn').forEach(btn => {
  btn.addEventListener('click', e => {
    const conf = confirm('Удалить взаправду?');

    if (conf) {
      btn.closest('form').submit();
    }
  });
})

document.querySelectorAll('.edit-btn').forEach(btn => {
  btn.addEventListener('click', e => {
    btn.closest('form').submit();
  });
})