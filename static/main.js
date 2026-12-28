// Global confetti helper
window.fireConfettiBurst = function () {
  try {
    const duration = 2000;
    const animationEnd = Date.now() + duration;
    const defaults = { 
      startVelocity: 26, 
      spread: 360, 
      ticks: 90, 
      zIndex: 9999, 
      scalar: 1.2,
      colors: ['#f472b6', '#c084fc', '#fdf2f8', '#fbbf24', '#34d399', '#f3e8ff']
    };

    function randomInRange(min, max) { return Math.random() * (max - min) + min; }

    const interval = setInterval(function () {
      const timeLeft = animationEnd - Date.now();
      if (timeLeft <= 0) { return clearInterval(interval); }
      const particleCount = 45 * (timeLeft / duration);
      confetti(Object.assign({}, defaults, { 
        particleCount, 
        origin: { x: randomInRange(0.1, 0.3), y: Math.random() - 0.2 } 
      }));
      confetti(Object.assign({}, defaults, { 
        particleCount, 
        origin: { x: randomInRange(0.7, 0.9), y: Math.random() - 0.2 } 
      }));
    }, 180);

    // Heart-shaped confetti
    setTimeout(() => {
      confetti({
        particleCount: 30,
        spread: 60,
        origin: { y: 0.6 },
        shapes: ['circle', 'circle'],
        colors: ['#f472b6', '#c084fc']
      });
    }, 500);
  } catch (e) {
    // noop
  }
};