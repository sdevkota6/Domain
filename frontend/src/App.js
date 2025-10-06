import React from "react";
import "./App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import Header from "./components/Header";
import Hero from "./components/Hero";
import DomainAnalysis from "./components/DomainAnalysis";
import Features from "./components/Features";
import Pricing from "./components/Pricing";
import FAQ from "./components/FAQ";
import Footer from "./components/Footer";

const Home = () => {
  return (
    <div>
      <Header />
      <Hero />
      <DomainAnalysis />
      <Features />
      <Pricing />
      <FAQ />
      <Footer />
    </div>
  );
};

function App() {
  return (
    <div className="App">
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/domains" element={<Home />} />
          <Route path="/pricing" element={<Home />} />
          <Route path="/faq" element={<Home />} />
          <Route path="/login" element={<Home />} />
        </Routes>
      </BrowserRouter>
    </div>
  );
}

export default App;