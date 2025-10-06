import React, { useEffect, useState } from 'react';
import { Button } from './ui/button';
import { domainApi } from '../services/api';

const Hero = () => {
  const [stats, setStats] = useState({
    domains_analyzed: '170,000+',
    daily_analysis: '50,000+',
    surface_rate: '< 25%',
    junk_filtered: '100%'
  });

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const platformStats = await domainApi.getStats();
        setStats(platformStats);
      } catch (error) {
        console.error('Failed to fetch platform stats:', error);
        // Keep default values on error
      }
    };

    fetchStats();
  }, []);

  return (
    <section className="bg-white py-20">
      <div className="container mx-auto px-4 text-center">
        <div className="max-w-4xl mx-auto">
          <div className="mb-6">
            <span className="inline-block bg-purple-100 text-purple-700 px-4 py-2 rounded-full text-sm font-medium mb-8">
              AI-Powered Domain Discovery
            </span>
          </div>
          
          <h1 className="text-5xl md:text-6xl font-bold text-gray-900 mb-6 leading-tight">
            Find High Value <br />
            <span className="text-purple-600">Expired Domains</span>
          </h1>
          
          <p className="text-xl text-gray-600 mb-4">
            We find the hidden gems with real value.
          </p>
          <p className="text-lg text-gray-500 mb-12">
            Skip the junk.
          </p>
          
          <div className="flex flex-col sm:flex-row gap-4 justify-center mb-16">
            <Button className="bg-purple-600 hover:bg-purple-700 text-white px-8 py-4 text-lg rounded-lg">
              Get Started
            </Button>
            <Button variant="outline" className="border-gray-300 text-gray-700 hover:bg-gray-50 px-8 py-4 text-lg rounded-lg">
              Browse Domains
            </Button>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-3xl mx-auto text-center">
            <div>
              <div className="text-2xl font-bold text-gray-900 mb-2">{stats.domains_analyzed || '170,000+'}</div>
              <div className="text-gray-600">domains analyzed daily</div>
            </div>
            <div>
              <div className="text-2xl font-bold text-gray-900 mb-2">{stats.surface_rate || '< 25%'}</div>
              <div className="text-gray-600">of analyzed domains</div>
            </div>
            <div>
              <div className="text-2xl font-bold text-gray-900 mb-2">{stats.junk_filtered || '100%'}</div>
              <div className="text-gray-600">junk filtered out</div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default Hero;