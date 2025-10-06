import React from 'react';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { Badge } from './ui/badge';
import { Check } from 'lucide-react';

const Pricing = () => {
  const plans = [
    {
      name: "Free Trial",
      price: "7 days then $19/week",
      description: "",
      features: [
        "Unlimited domain searches",
        "Advanced filtering and sorting",
        "Email alerts for new domains",
        "List your own domains for sale",
        "Priority support",
        "API access"
      ],
      buttonText: "Start Free Trial",
      buttonVariant: "outline",
      popular: false
    },
    {
      name: "$49/month",
      price: "cancel anytime",
      description: "SAVE 43%",
      features: [
        "Unlimited domain searches",
        "Advanced filtering and sorting",
        "Email alerts for new domains",
        "List your own domains for sale",
        "Priority support",
        "API access"
      ],
      buttonText: "Subscribe Now",
      buttonVariant: "default",
      popular: true
    },
    {
      name: "$199/year",
      price: "cancel anytime",
      description: "SAVE 81%",
      features: [
        "Unlimited domain searches",
        "Advanced filtering and sorting",
        "Email alerts for new domains",
        "List your own domains for sale",
        "Priority support",
        "API access"
      ],
      buttonText: "Subscribe Now",
      buttonVariant: "default",
      popular: false
    }
  ];

  return (
    <section className="bg-gray-50 py-20">
      <div className="container mx-auto px-4">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-16">
            <h2 className="text-4xl font-bold text-gray-900 mb-4">
              Simple, Transparent Pricing
            </h2>
            <p className="text-xl text-gray-600">
              The best domains disappear quickly. Join the smart money already profiting from our discoveries.
            </p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {plans.map((plan, index) => (
              <Card key={index} className={`relative border ${plan.popular ? 'border-purple-500 shadow-xl' : 'border-gray-200'} hover:shadow-lg transition-shadow duration-300`}>
                {plan.popular && (
                  <div className="absolute top-0 left-1/2 transform -translate-x-1/2 -translate-y-1/2">
                    <Badge className="bg-purple-600 text-white px-4 py-1">Most Popular</Badge>
                  </div>
                )}
                
                <CardHeader className="text-center pb-4">
                  {plan.description && (
                    <Badge className="bg-green-100 text-green-800 mb-4 mx-auto w-fit">
                      {plan.description}
                    </Badge>
                  )}
                  <CardTitle className="text-2xl font-bold text-gray-900 mb-2">
                    {plan.name}
                  </CardTitle>
                  <p className="text-gray-600">{plan.price}</p>
                </CardHeader>
                
                <CardContent className="pt-4">
                  <ul className="space-y-4 mb-8">
                    {plan.features.map((feature, featureIndex) => (
                      <li key={featureIndex} className="flex items-start space-x-3">
                        <Check className="w-5 h-5 text-green-500 mt-0.5 flex-shrink-0" />
                        <span className="text-gray-700">{feature}</span>
                      </li>
                    ))}
                  </ul>
                  
                  <Button 
                    className={`w-full py-3 ${plan.buttonVariant === 'default' ? 'bg-purple-600 hover:bg-purple-700 text-white' : 'border-gray-300 text-gray-700 hover:bg-gray-50'}`}
                    variant={plan.buttonVariant}
                  >
                    {plan.buttonText}
                  </Button>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
};

export default Pricing;