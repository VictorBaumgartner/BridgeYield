import React, { useState } from 'react';
import Navbar from './components/Navbar';
import Hero from './components/Hero';
import CarSection from './components/CarSection';

function App() {
  const [cart, setCart] = useState([]);

  const addToCart = (car) => {
    setCart([...cart, car]);
    alert(`${car.name} added to cart!`);
  };

  return (
    <div className="App">
      <Navbar cartCount={cart.length} />
      <Hero />
      <CarSection addToCart={addToCart} />
      <footer style={{
        padding: '4rem 3rem',
        background: '#050505',
        borderTop: '1px solid rgba(255, 255, 255, 0.05)',
        textAlign: 'center'
      }}>
        <p style={{ opacity: 0.5, fontSize: '0.9rem' }}>
          © 2025 EXOTIC DRIVE. ALL RIGHTS RESERVED.
        </p>
      </footer>
    </div>
  );
}

export default App;
