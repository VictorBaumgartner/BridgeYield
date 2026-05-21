import React, { useRef } from 'react';
import gsap from 'gsap';

const CarCard = ({ car, addToCart }) => {
  const cardRef = useRef();
  const imageRef = useRef();
  const overlayRef = useRef();

  const onMouseEnter = () => {
    gsap.to(imageRef.current, { scale: 1.1, duration: 0.6, ease: 'power2.out' });
    gsap.to(overlayRef.current, { opacity: 1, duration: 0.4 });
  };

  const onMouseLeave = () => {
    gsap.to(imageRef.current, { scale: 1, duration: 0.6, ease: 'power2.out' });
    gsap.to(overlayRef.current, { opacity: 0, duration: 0.4 });
  };

  return (
    <div
      ref={cardRef}
      className="glass-morphism"
      style={{
        position: 'relative',
        overflow: 'hidden',
        height: '400px',
        cursor: 'pointer'
      }}
      onMouseEnter={onMouseEnter}
      onMouseLeave={onMouseLeave}
    >
      <img
        ref={imageRef}
        src={car.image}
        alt={car.name}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'cover'
        }}
      />

      <div
        ref={overlayRef}
        style={{
          position: 'absolute',
          bottom: 0,
          left: 0,
          width: '100%',
          padding: '2rem',
          background: 'linear-gradient(to top, rgba(0,0,0,0.9), transparent)',
          opacity: 0,
          display: 'flex',
          flexDirection: 'column',
          justifyContent: 'flex-end',
          height: '100%'
        }}
      >
        <h3 style={{ fontSize: '1.5rem', marginBottom: '0.5rem' }}>{car.brand} {car.name}</h3>
        <p style={{ fontSize: '1.2rem', color: '#ff3e3e', fontWeight: 'bold', marginBottom: '1rem' }}>
          ${car.price.toLocaleString()}
        </p>
        <button
          onClick={() => addToCart(car)}
          style={{
            background: '#ff3e3e',
            color: 'white',
            padding: '0.8rem 1.5rem',
            borderRadius: '4px',
            fontWeight: 'bold',
            textTransform: 'uppercase',
            width: 'fit-content'
          }}
        >
          Add to Cart
        </button>
      </div>

      <div style={{
        position: 'absolute',
        top: '1rem',
        left: '1rem',
        background: 'rgba(0,0,0,0.5)',
        padding: '0.2rem 0.8rem',
        borderRadius: '20px',
        fontSize: '0.8rem'
      }}>
        {car.brand}
      </div>
    </div>
  );
};

export default CarCard;
