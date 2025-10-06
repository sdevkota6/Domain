import React, { useEffect, useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Badge } from './ui/badge';
import { domainApi } from '../services/api';
import { Loader2 } from 'lucide-react';

const DomainAnalysis = () => {
  const [featuredDomain, setFeaturedDomain] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchFeaturedDomain = async () => {
      try {
        setLoading(true);
        const domain = await domainApi.getFeaturedDomain();
        setFeaturedDomain(domain);
      } catch (error) {
        console.error('Failed to fetch featured domain:', error);
        setError('Failed to load domain analysis');
      } finally {
        setLoading(false);
      }
    };

    fetchFeaturedDomain();
  }, []);

  if (loading) {
    return (
      <section className="bg-gray-50 py-20">
        <div className="container mx-auto px-4">
          <div className="max-w-6xl mx-auto text-center">
            <Loader2 className="w-8 h-8 animate-spin mx-auto mb-4 text-purple-600" />
            <p className="text-gray-600">Loading domain analysis...</p>
          </div>
        </div>
      </section>
    );
  }

  if (error || !featuredDomain) {
    return (
      <section className="bg-gray-50 py-20">
        <div className="container mx-auto px-4">
          <div className="max-w-6xl mx-auto text-center">
            <p className="text-red-600 mb-4">{error || 'No featured domain available'}</p>
            <button 
              onClick={() => window.location.reload()} 
              className="text-purple-600 hover:text-purple-700"
            >
              Try again
            </button>
          </div>
        </div>
      </section>
    );
  }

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
                <CardTitle className="text-2xl">{featuredDomain.domain}</CardTitle>
                <Badge className="bg-green-100 text-green-800 text-lg px-4 py-2">
                  SnagScore: {featuredDomain.snag_score}
                </Badge>
              </div>
              <div className="flex items-center space-x-4 text-sm text-gray-600">
                <span>{featuredDomain.tld}</span>
                <span>{featuredDomain.length} chars</span>
              </div>
            </CardHeader>
            
            <CardContent className="p-6">
              <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
                <div className="text-center">
                  <div className="text-sm text-gray-500 mb-2">Authority</div>
                  <div className="text-2xl font-bold text-gray-900">TF {featuredDomain.trust_flow}</div>
                </div>
                <div className="text-center">
                  <div className="text-sm text-gray-500 mb-2">Backlinks</div>
                  <div className="text-lg font-semibold text-gray-900">{featuredDomain.backlinks.domains} domains</div>
                  <div className="text-sm text-gray-600">{featuredDomain.backlinks.total} total links</div>
                </div>
                <div className="text-center">
                  <div className="text-sm text-gray-500 mb-2">Age</div>
                  <div className="text-lg font-semibold text-gray-900">{featuredDomain.age.years} years</div>
                  <div className="text-sm text-gray-600">Exp: {featuredDomain.age.expiry_date}</div>
                </div>
                <div className="text-center">
                  <div className="text-sm text-gray-500 mb-2">Brandability</div>
                  <div className="text-2xl font-bold text-gray-900">{featuredDomain.brandability}</div>
                  <div className="text-sm text-gray-600">{featuredDomain.categories.join(', ')}</div>
                </div>
              </div>

              <div className="bg-gray-50 rounded-lg p-6">
                <h4 className="text-lg font-semibold text-gray-900 mb-4">AI Analysis</h4>
                <p className="text-gray-700 mb-6">
                  {featuredDomain.analysis.summary}
                </p>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  <div>
                    <h5 className="font-semibold text-green-700 mb-3">Strengths</h5>
                    <ul className="space-y-2 text-sm text-gray-700">
                      {featuredDomain.analysis.strengths.map((strength, index) => (
                        <li key={index}>• {strength}</li>
                      ))}
                    </ul>
                  </div>
                  
                  <div>
                    <h5 className="font-semibold text-red-700 mb-3">Weaknesses</h5>
                    <ul className="space-y-2 text-sm text-gray-700">
                      {featuredDomain.analysis.weaknesses.map((weakness, index) => (
                        <li key={index}>• {weakness}</li>
                      ))}
                    </ul>
                  </div>
                </div>

                <div className="mt-6">
                  <h5 className="font-semibold text-purple-700 mb-3">Use Cases</h5>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-2 text-sm text-gray-700">
                    {featuredDomain.analysis.use_cases.map((useCase, index) => (
                      <div key={index}>• {useCase}</div>
                    ))}
                  </div>
                </div>

                <div className="mt-6 flex items-center justify-between">
                  <div>
                    <span className="text-sm text-gray-500">Investment Rating: </span>
                    <Badge className="bg-green-100 text-green-800">{featuredDomain.analysis.rating}</Badge>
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