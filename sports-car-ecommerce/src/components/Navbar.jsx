import React from 'react';
import { ShoppingCart, Car } from 'lucide-react';

const Navbar = ({ cartCount }) => {
  return (
    <nav style={{
      position: 'fixed',
      top: 0,
      width: '100%',
      zIndex: 1000,
      display: 'flex',
      justifyContent: 'space-between',
      alignItems: 'center',
      padding: '1.5rem 3rem',
      background: 'rgba(10, 10, 10, 0.8)',
      backdropFilter: 'blur(10px)',
      borderBottom: '1px solid rgba(255, 255, 255, 0.1)'
    }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
        <Car size={32} color="#ff3e3e" />
        <h1 style={{ fontSize: '1.5rem', fontWeight: 'bold' }}>EXOTIC<span>DRIVE</span></h1>
      </div>

      <div style={{ display: 'flex', gap: '2rem' }}>
        <a href="#hero" style={{ textDecoration: 'none', color: 'white', fontWeight: '500' }}>HOME</a>
        <a href="#collection" style={{ textDecoration: 'none', color: 'white', fontWeight: '500' }}>COLLECTION</a>
      </div>

      <div style={{ position: 'relative', cursor: 'pointer' }}>
        <ShoppingCart size={24} />
        {cartCount > 0 && (
          <span style={{
            position: 'absolute',
            top: '-8px',
            right: '-8px',
            background: '#ff3e3e',
            color: 'white',
            borderRadius: '50%',
            padding: '2px 6px',
            fontSize: '12px'
          }}>{cartCount}</span>
        )}
      </div>
    </nav>
  );
};

export default Navbar;
