import React, { useLayoutEffect, useRef } from 'react';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { cars } from '../data/cars';
import CarCard from './CarCard';

gsap.registerPlugin(ScrollTrigger);

const CarSection = ({ addToCart }) => {
  const sectionRef = useRef();
  const gridRef = useRef();

  useLayoutEffect(() => {
    const ctx = gsap.context(() => {
      const cards = gridRef.current.children;

      gsap.from(cards, {
        opacity: 0,
        y: 100,
        stagger: 0.2,
        duration: 1,
        ease: 'power3.out',
        scrollTrigger: {
          trigger: gridRef.current,
          start: 'top 80%',
          toggleActions: 'play none none none'
        }
      });
    }, sectionRef);

    return () => ctx.revert();
  }, []);

  return (
    <section
      id="collection"
      ref={sectionRef}
      style={{
        padding: '8rem 3rem',
        minHeight: '100vh',
        background: '#0a0a0a'
      }}
    >
      <div style={{ textAlign: 'center', marginBottom: '5rem' }}>
        <h2 style={{ fontSize: '3rem', fontWeight: '800' }}>
          CURATED <span style={{ color: '#ff3e3e' }}>COLLECTION</span>
        </h2>
        <div style={{
          width: '80px',
          height: '4px',
          background: '#ff3e3e',
          margin: '1.5rem auto'
        }} />
      </div>

      <div
        ref={gridRef}
        style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(350px, 1fr))',
          gap: '2rem',
          maxWidth: '1400px',
          margin: '0 auto'
        }}
      >
        {cars.map(car => (
          <CarCard key={car.id} car={car} addToCart={addToCart} />
        ))}
      </div>
    </section>
  );
};

export default CarSection;
