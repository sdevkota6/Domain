import React from 'react';
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from './ui/accordion';

const FAQ = () => {
  const faqs = [
    {
      question: "How does NameSnag find valuable domains?",
      answer: "NameSnag uses advanced AI algorithms to analyze over 50,000 expired domains daily. We evaluate each domain based on multiple factors including domain authority, backlinks, age, brandability, and trust flow to calculate our proprietary SnagScore™."
    },
    {
      question: "What makes a domain valuable?",
      answer: "Valuable domains typically have high domain authority, quality backlinks, memorable names, commercial keywords, and a clean history. Our AI evaluates all these factors plus market trends to identify domains with the highest resale potential."
    },
    {
      question: "How do alerts work?",
      answer: "Set your criteria (minimum SnagScore, TLD preferences, keywords, etc.) and we'll send you instant email notifications when matching domains become available. Pro users can create unlimited alerts with advanced filters."
    },
    {
      question: "Can I cancel anytime?",
      answer: "Yes! You can cancel your subscription at any time from your account settings. There are no long-term contracts or cancellation fees. You'll continue to have access until the end of your billing period."
    }
  ];

  return (
    <section className="bg-white py-20">
      <div className="container mx-auto px-4">
        <div className="max-w-4xl mx-auto">
          <div className="text-center mb-16">
            <h2 className="text-4xl font-bold text-gray-900 mb-4">
              Frequently Asked Questions
            </h2>
          </div>

          <Accordion type="single" collapsible className="w-full space-y-4">
            {faqs.map((faq, index) => (
              <AccordionItem key={index} value={`item-${index}`} className="border border-gray-200 rounded-lg px-6">
                <AccordionTrigger className="text-left text-lg font-semibold text-gray-900 hover:no-underline py-6">
                  {faq.question}
                </AccordionTrigger>
                <AccordionContent className="text-gray-700 pb-6">
                  {faq.answer}
                </AccordionContent>
              </AccordionItem>
            ))}
          </Accordion>
        </div>
      </div>
    </section>
  );
};

export default FAQ;