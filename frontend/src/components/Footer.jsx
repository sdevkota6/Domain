import React from 'react';
import { Button } from './ui/button';

const Footer = () => {
  return (
    <footer className="bg-gray-900 text-white py-20">
      <div className="container mx-auto px-4">
        <div className="max-w-4xl mx-auto text-center">
          <h2 className="text-4xl font-bold mb-4">
            Ready to Supercharge Your SEO Strategy?
          </h2>
          <p className="text-xl text-gray-300 mb-12">
            Join SEO professionals using NameSnag to discover high-authority expired domains
          </p>
          
          <div className="flex flex-col sm:flex-row gap-4 justify-center mb-16">
            <Button className="bg-purple-600 hover:bg-purple-700 text-white px-8 py-4 text-lg rounded-lg">
              Get Started Free
            </Button>
            <Button variant="outline" className="border-gray-400 text-gray-300 hover:bg-gray-800 hover:text-white px-8 py-4 text-lg rounded-lg">
              Sign in with Email
            </Button>
          </div>
          
          <div className="border-t border-gray-700 pt-8">
            <div className="flex items-center justify-center space-x-2 mb-4">
              <div className="w-8 h-8 bg-purple-600 rounded-lg flex items-center justify-center">
                <span className="text-white font-bold text-lg">N</span>
              </div>
              <span className="text-xl font-bold">NameSnag</span>
            </div>
            <p className="text-gray-400 text-sm">
              © 2024 NameSnag. All rights reserved.
            </p>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;