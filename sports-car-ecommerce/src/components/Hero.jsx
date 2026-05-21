import React, { useLayoutEffect, useRef } from 'react';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

const Hero = () => {
  const containerRef = useRef();
  const bgRef = useRef();
  const titleRef = useRef();

  useLayoutEffect(() => {
    const ctx = gsap.context(() => {
      // Entrance animation
      gsap.from(titleRef.current, {
        y: 100,
        opacity: 0,
        duration: 1.5,
        ease: 'power4.out'
      });

      // Parallax effect
      gsap.to(bgRef.current, {
        yPercent: 20,
        ease: 'none',
        scrollTrigger: {
          trigger: containerRef.current,
          start: 'top top',
          end: 'bottom top',
          scrub: true
        }
      });

      gsap.to(titleRef.current, {
        yPercent: -50,
        ease: 'none',
        scrollTrigger: {
          trigger: containerRef.current,
          start: 'top top',
          end: 'bottom top',
          scrub: true
        }
      });
    }, containerRef);

    return () => ctx.revert();
  }, []);

  return (
    <section id="hero" ref={containerRef} className="parallax-container">
      <div
        ref={bgRef}
        className="parallax-bg"
        style={{
          backgroundImage: 'linear-gradient(rgba(0,0,0,0.3), rgba(0,0,0,0.7)), url("https://images.unsplash.com/photo-1603584173870-7f3ca9013233?auto=format&fit=crop&q=80&w=2000")'
        }}
      />
      <div style={{ textAlign: 'center', zIndex: 1 }}>
        <h2
          ref={titleRef}
          style={{
            fontSize: 'clamp(3rem, 10vw, 8rem)',
            fontWeight: '900',
            lineHeight: 0.9
          }}
        >
          PURE<br />
          <span style={{ color: '#ff3e3e' }}>ADRENALINE</span>
        </h2>
        <p style={{ marginTop: '2rem', fontSize: '1.2rem', maxWidth: '600px', margin: '2rem auto 0', opacity: 0.8 }}>
          Experience the ultimate fusion of engineering excellence and artistic design.
          Your journey into the world of elite performance starts here.
        </p>
      </div>
    </section>
  );
};

export default Hero;
