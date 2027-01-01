// The board game on a page of its own: two boards, one at a time. ../lectures/lib/scenes.js plays them; this file turns
// from one to the other and lets a sentence play its requirement.
{
  const tabs = [...document.querySelectorAll('[role=tab]')],
    boards = tabs.map((t) => document.getElementById(t.getAttribute('aria-controls')));
  const show = (i) => {
    tabs.forEach((t, k) => {
      t.setAttribute('aria-selected', k === i);
      t.tabIndex = k === i ? 0 : -1;
      boards[k].classList.toggle('present', k === i);
    });
    tabs[i].classList.remove('onward');
  };
  const named = () =>
    Math.max(
      0,
      tabs.findIndex((t) => `#${t.dataset.name}` === location.hash),
    );
  const open = (i) => {
    show(i);
    history.replaceState(null, '', `#${tabs[i].dataset.name}`);
    document.querySelector('.reveal').scrollTop = 0;
  };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => open(i));
    t.addEventListener('keydown', (e) => {
      const to = { ArrowLeft: 0, Home: 0, ArrowRight: 1, End: 1 }[e.key];
      if (to === undefined) return;
      e.preventDefault();
      open(to);
      tabs[to].focus();
    });
  });
  addEventListener('hashchange', () => show(named()));
  boards.forEach((board, i) => {
    const list = [...board.querySelectorAll('li')];
    list.forEach((li, k) =>
      li.addEventListener('click', () => {
        if (String(getSelection())) return; // somebody marks words to copy them
        document.body.classList.add('played');
        board.dispatchEvent(new CustomEvent('step', { detail: { step: k + 1, live: true, chosen: k + 1 } }));
      }),
    );
    board.addEventListener('taken', ({ detail: no }) => {
      // somebody plays on the board: its sentence comes into sight, and after the last one the other board calls
      document.body.classList.add('played');
      const box = board.querySelector('.beside'),
        past = (side) => list[no - 1].getBoundingClientRect()[side] - box.getBoundingClientRect()[side];
      if (past('bottom') > 0) box.scrollTop += past('bottom') + 8;
      if (past('top') < 0) box.scrollTop += past('top') - 8; // at least its first words
      if (no === list.length && !i) tabs[1].classList.add('onward');
    });
  });
  // A page that shows this one in a frame may forbid it to send forms. The chat room sends nothing anywhere: it only
  // needs to hear of the message.
  const form = document.querySelector('.chat form'),
    send = (e) => {
      e.preventDefault();
      form.dispatchEvent(new Event('submit', { cancelable: true }));
    };
  form.querySelector('button').addEventListener('click', send);
  form.querySelector('input').addEventListener('keydown', (e) => e.key === 'Enter' && !e.isComposing && send(e));
  show(named());
}
