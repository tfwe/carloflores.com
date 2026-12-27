(() => {
  'use strict';

  // One-click copy email buttons with live visual confirmation.
  const copyButtons = document.querySelectorAll('[data-copy-email]');
  copyButtons.forEach((btn) => {
    const labelEl = btn.querySelector('.btn-label');
    const hintEl = btn.querySelector('.btn-hint');
    const origLabel = labelEl ? labelEl.textContent : '';
    const origHint = hintEl ? hintEl.textContent : '';
    let resetTimer = null;

    btn.addEventListener('click', async () => {
      const email = btn.getAttribute('data-copy-email') || '';
      try {
        await navigator.clipboard.writeText(email);
      } catch {
        const input = document.createElement('textarea');
        input.value = email;
        input.setAttribute('readonly', '');
        input.style.position = 'fixed';
        input.style.opacity = '0';
        document.body.appendChild(input);
        input.select();
        document.execCommand('copy');
        document.body.removeChild(input);
      }

      if (hintEl) {
        hintEl.textContent = 'Copied';
      } else if (labelEl) {
        labelEl.textContent = 'Copied!';
      }

      if (resetTimer) window.clearTimeout(resetTimer);
      resetTimer = window.setTimeout(() => {
        if (hintEl) {
          hintEl.textContent = origHint;
        } else if (labelEl) {
          labelEl.textContent = origLabel;
        }
      }, 2000);
    });
  });

  // Subtle section reveal respecting prefers-reduced-motion.
  const sections = document.querySelectorAll('.reveal');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reducedMotion || !('IntersectionObserver' in window)) {
    sections.forEach((el) => el.classList.add('is-visible'));
    return;
  }

  const observer = new IntersectionObserver(
    (entries, obs) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          obs.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.08, rootMargin: '0px 0px -24px 0px' }
  );

  sections.forEach((el) => observer.observe(el));
})();
