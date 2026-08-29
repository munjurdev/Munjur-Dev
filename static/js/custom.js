// ============================================
// Custom Improvements for MunjurDev Portfolio
// ============================================

document.addEventListener('DOMContentLoaded', function () {

  // ----- New Preloader Animation -----
  var preloader = document.querySelector('.art-preloader');
  if (preloader) {
    setTimeout(function () {
      preloader.classList.add('preloader-exit');
      setTimeout(function () {
        preloader.style.display = 'none';
      }, 600);
    }, 3200);
  }

  // ----- Dark/Light Mode Toggle -----
  var modeToggle = document.createElement('button');
  modeToggle.className = 'mode-toggle';
  modeToggle.setAttribute('aria-label', 'Toggle dark/light mode');
  modeToggle.innerHTML = '<i class="fas fa-moon"></i>';
  document.body.appendChild(modeToggle);

  var savedMode = localStorage.getItem('mode');
  if (savedMode === 'light') {
    document.body.classList.add('light-mode');
    modeToggle.innerHTML = '<i class="fas fa-sun"></i>';
  }

  modeToggle.addEventListener('click', function () {
    document.body.classList.toggle('light-mode');
    var isLight = document.body.classList.contains('light-mode');
    modeToggle.innerHTML = isLight ? '<i class="fas fa-sun"></i>' : '<i class="fas fa-moon"></i>';
    localStorage.setItem('mode', isLight ? 'light' : 'dark');
  });

  // ----- Scroll-to-Top Button -----
  var scrollTopBtn = document.createElement('button');
  scrollTopBtn.className = 'scroll-top';
  scrollTopBtn.setAttribute('aria-label', 'Scroll to top');
  scrollTopBtn.innerHTML = '<i class="fas fa-arrow-up"></i>';
  document.body.appendChild(scrollTopBtn);

  // Use Scrollbar.js scroll event instead of window scroll
  function initScrollTop(scrollbarEl) {
    if (!scrollbarEl) return;
    scrollbarEl.addEventListener('scroll', function () {
      if (scrollbarEl.scrollTop > 300) {
        scrollTopBtn.classList.add('visible');
      } else {
        scrollTopBtn.classList.remove('visible');
      }
    });
  }

  // Init for main scrollbar
  var mainScrollbar = document.getElementById('scrollbar');
  initScrollTop(mainScrollbar);

  scrollTopBtn.addEventListener('click', function () {
    var sb = document.getElementById('scrollbar');
    if (sb && sb.scrollbar) {
      sb.scrollbar.scrollTo(0, 0, { animation: 500 });
    }
  });

  // ----- Smooth Reveal on Scroll (works with Scrollbar.js) -----
  function initScrollReveal(scrollbarEl) {
    if (!scrollbarEl || !scrollbarEl.scrollbar) return;

    var animateElements = document.querySelectorAll(
      '.art-card, .art-a.art-service-icon-box, .art-a.art-price, .art-a.art-blog-card, .art-a.art-testimonial, .art-counter-frame, .art-timeline-item'
    );

    // Set initial hidden state
    animateElements.forEach(function (el) {
      el.style.opacity = '0';
      el.style.transform = 'translateY(20px)';
      el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    });

    // Check visibility on scroll
    scrollbarEl.scrollbar.addListener(function () {
      var scrollTop = scrollbarEl.scrollbar.scrollTop;
      var scrollHeight = scrollbarEl.scrollHeight - scrollbarEl.clientHeight;

      animateElements.forEach(function (el) {
        if (el.style.opacity === '1') return; // already revealed

        var rect = el.getBoundingClientRect();
        var containerRect = scrollbarEl.getBoundingClientRect();

        if (rect.top < containerRect.bottom - 50) {
          el.style.opacity = '1';
          el.style.transform = 'translateY(0)';
        }
      });
    });

    // Trigger initial check
    scrollbarEl.scrollbar.update();
  }

  // Wait for Scrollbar.js to initialize
  setTimeout(function () {
    initScrollReveal(document.getElementById('scrollbar'));
  }, 100);

  // ----- Counter Animation -----
  var counters = document.querySelectorAll('.art-counter');
  var counterAnimated = false;

  function animateCounters() {
    if (counterAnimated) return;
    counterAnimated = true;

    counters.forEach(function (counter) {
      var target = parseInt(counter.textContent);
      if (isNaN(target)) return;
      var current = 0;
      var increment = target / 50;
      var timer = setInterval(function () {
        current += increment;
        if (current >= target) {
          counter.textContent = target;
          clearInterval(timer);
        } else {
          counter.textContent = Math.floor(current);
        }
      }, 30);
    });
  }

  // Trigger counters when scrolled into view
  var mainSb = document.getElementById('scrollbar');
  if (mainSb && mainSb.scrollbar) {
    mainSb.scrollbar.addListener(function () {
      var counterFrame = document.querySelector('.art-counter-frame');
      if (counterFrame) {
        var rect = counterFrame.getBoundingClientRect();
        if (rect.top < window.innerHeight) {
          animateCounters();
        }
      }
    });
  }

  // ----- Re-init on Swup page transition -----
  document.addEventListener('swup:contentReplaced', function () {
    // Wait for new content + Scrollbar.js re-init
    setTimeout(function () {
      var sb = document.getElementById('scrollbar');
      if (sb && sb.scrollbar) {
        // Re-bind scroll-to-top
        sb.scrollbar.addListener(function () {
          if (sb.scrollbar.scrollTop > 300) {
            scrollTopBtn.classList.add('visible');
          } else {
            scrollTopBtn.classList.remove('visible');
          }
        });

        // Re-init scroll reveal
        var animateElements = document.querySelectorAll(
          '.art-card, .art-a.art-service-icon-box, .art-a.art-price, .art-a.art-blog-card, .art-a.art-testimonial, .art-counter-frame, .art-timeline-item'
        );

        animateElements.forEach(function (el) {
          el.style.opacity = '0';
          el.style.transform = 'translateY(20px)';
          el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        });

        sb.scrollbar.addListener(function () {
          var containerRect = sb.getBoundingClientRect();
          animateElements.forEach(function (el) {
            if (el.style.opacity === '1') return;
            var rect = el.getBoundingClientRect();
            if (rect.top < containerRect.bottom - 50) {
              el.style.opacity = '1';
              el.style.transform = 'translateY(0)';
            }
          });
        });

        sb.scrollbar.update();
      }
    }, 200);
  });

});
