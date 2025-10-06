import React from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Badge } from './ui/badge';

const DomainAnalysis = () => {
  return (
    <section className="bg-gray-50 py-20">
      <div className="container mx-auto px-4">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-16">
            <h2 className="text-4xl font-bold text-gray-900 mb-4">
              See Our AI in Action
            </h2>
            <p className="text-xl text-gray-600 mb-2">
              Live Domain Analysis Preview
            </p>
            <p className="text-gray-500">
              This is an actual domain from our database with full AI analysis
            </p>
          </div>

          <Card className="mb-8 shadow-lg">
            <CardHeader className="bg-white border-b">
              <div className="flex items-center justify-between">
                <CardTitle className="text-2xl">fatwear.com</CardTitle>
                <Badge className="bg-green-100 text-green-800 text-lg px-4 py-2">
                  SnagScore: 71
                </Badge>
              </div>
              <div className="flex items-center space-x-4 text-sm text-gray-600">
                <span>.com</span>
                <span>7 chars</span>
              </div>
            </CardHeader>
            
            <CardContent className="p-6">
              <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
                <div className="text-center">
                  <div className="text-sm text-gray-500 mb-2">Authority</div>
                  <div className="text-2xl font-bold text-gray-900">TF 24</div>
                </div>
                <div className="text-center">
                  <div className="text-sm text-gray-500 mb-2">Backlinks</div>
                  <div className="text-lg font-semibold text-gray-900">30 domains</div>
                  <div className="text-sm text-gray-600">42 total links</div>
                </div>
                <div className="text-center">
                  <div className="text-sm text-gray-500 mb-2">Age</div>
                  <div className="text-lg font-semibold text-gray-900">26 years</div>
                  <div className="text-sm text-gray-600">Exp: Sep 2025</div>
                </div>
                <div className="text-center">
                  <div className="text-sm text-gray-500 mb-2">Brandability</div>
                  <div className="text-2xl font-bold text-gray-900">85</div>
                  <div className="text-sm text-gray-600">Apparel, Fitness +1</div>
                </div>
              </div>

              <div className="bg-gray-50 rounded-lg p-6">
                <h4 className="text-lg font-semibold text-gray-900 mb-4">AI Analysis</h4>
                <p className="text-gray-700 mb-6">
                  Fatwear.com is a concise, seven-character domain with strong brandability and a solid trust flow, 
                  making it a promising asset for niche apparel or fitness-related ventures. Its 26-year age adds 
                  credibility and SEO value, while the name suggests a focus on plus-size or specialized clothing.
                </p>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  <div>
                    <h5 className="font-semibold text-green-700 mb-3">Strengths</h5>
                    <ul className="space-y-2 text-sm text-gray-700">
                      <li>• Short and memorable with only 7 characters</li>
                      <li>• Strong brandability score of 85/100</li>
                      <li>• Established domain age of 26 years</li>
                      <li>• Good trust flow (TF 24) indicating quality backlinks</li>
                    </ul>
                  </div>
                  
                  <div>
                    <h5 className="font-semibold text-red-700 mb-3">Weaknesses</h5>
                    <ul className="space-y-2 text-sm text-gray-700">
                      <li>• Moderate citation flow (CF 13) suggests limited backlink diversity</li>
                      <li>• Name may limit appeal to plus-size or niche markets only</li>
                      <li>• Potential for confusion with 'fat' as a negative term</li>
                      <li>• No data on spam but TF/CF ratio should be monitored</li>
                    </ul>
                  </div>
                </div>

                <div className="mt-6">
                  <h5 className="font-semibold text-purple-700 mb-3">Use Cases</h5>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-2 text-sm text-gray-700">
                    <div>• Plus-size clothing brand or e-commerce store</div>
                    <div>• Fitness apparel targeting body positivity</div>
                    <div>• Health and wellness blog focused on diverse body types</div>
                    <div>• Niche fashion line emphasizing comfort and style</div>
                  </div>
                </div>

                <div className="mt-6 flex items-center justify-between">
                  <div>
                    <span className="text-sm text-gray-500">Investment Rating: </span>
                    <Badge className="bg-green-100 text-green-800">Good</Badge>
                  </div>
                </div>
              </div>
            </CardContent>
          </Card>

          <div className="text-center">
            <p className="text-lg text-gray-600 mb-6">
              Want instant access to all domains?
            </p>
            <button className="bg-purple-600 hover:bg-purple-700 text-white px-8 py-4 text-lg rounded-lg transition-colors">
              Get Started
            </button>
          </div>
        </div>
      </div>
    </section>
  );
};

export default DomainAnalysis;