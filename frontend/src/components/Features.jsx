import React from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Shield, TrendingUp, Star, Bell, Filter, RefreshCw } from 'lucide-react';

const Features = () => {
  const features = [
    {
      icon: TrendingUp,
      title: "Trust Flow Analysis",
      description: "Find expired domains with high Trust Flow and clean backlink profiles for your SEO campaigns"
    },
    {
      icon: Shield,
      title: "Spam-Free Verification",
      description: "AI-powered viability check ensures only clean domains without penalty history make it to your dashboard"
    },
    {
      icon: Star,
      title: "SnagScore™ SEO Metrics",
      description: "Comprehensive scoring combining Trust Flow, referring domains, age, and link quality in one number"
    },
    {
      icon: Bell,
      title: "Early Access Alerts",
      description: "Get notified before domains hit public marketplaces - crucial advantage for competitive SEO niches"
    },
    {
      icon: Filter,
      title: "Advanced SEO Filters",
      description: "Filter by Trust Flow, edu/gov links, domain age, and spam scores"
    },
    {
      icon: RefreshCw,
      title: "Replace Manual Research",
      description: "Stop juggling Moz, Majestic, and Ahrefs. Get all metrics analyzed and scored automatically"
    }
  ];

  return (
    <section className="bg-white py-20">
      <div className="container mx-auto px-4">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-16">
            <h2 className="text-4xl font-bold text-gray-900 mb-4">
              Everything SEO Professionals Need
            </h2>
            <p className="text-xl text-gray-600 max-w-3xl mx-auto">
              Stop wasting time on manual research. Get comprehensive domain analysis with DA, Trust Flow, 
              and clean backlink verification in one platform
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {features.map((feature, index) => {
              const IconComponent = feature.icon;
              return (
                <Card key={index} className="border border-gray-200 hover:shadow-lg transition-shadow duration-300">
                  <CardHeader>
                    <div className="w-12 h-12 bg-purple-100 rounded-lg flex items-center justify-center mb-4">
                      <IconComponent className="w-6 h-6 text-purple-600" />
                    </div>
                    <CardTitle className="text-xl font-semibold text-gray-900">
                      {feature.title}
                    </CardTitle>
                  </CardHeader>
                  <CardContent>
                    <p className="text-gray-600">
                      {feature.description}
                    </p>
                  </CardContent>
                </Card>
              );
            })}
          </div>
        </div>
      </div>
    </section>
  );
};

export default Features;