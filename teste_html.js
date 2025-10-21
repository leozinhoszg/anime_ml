useEffect(() => {
  const animation = anime({
    targets: '.card',
    translateY: [-50, 0],
    opacity: [0, 1],
    duration: 600,
    easing: 'easeOutCubic',
    delay: 0,
    scale: [1, 1.05, 1],
    duration: 300,
    easing: 'easeInOutQuad',
  });

  return () => {
    animation.remove();
  };
}, []);

[DESAFIO]

O an