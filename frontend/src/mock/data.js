// Mock data for NameSnag application
export const mockDomains = [
  {
    id: 1,
    domain: "fatwear.com",
    tld: ".com",
    length: 7,
    snagScore: 71,
    trustFlow: 24,
    citationFlow: 13,
    backlinks: {
      domains: 30,
      total: 42
    },
    age: {
      years: 26,
      expiry: "Sep 2025"
    },
    brandability: 85,
    categories: ["Apparel", "Fitness"],
    analysis: {
      summary: "Fatwear.com is a concise, seven-character domain with strong brandability and a solid trust flow, making it a promising asset for niche apparel or fitness-related ventures. Its 26-year age adds credibility and SEO value, while the name suggests a focus on plus-size or specialized clothing.",
      strengths: [
        "Short and memorable with only 7 characters",
        "Strong brandability score of 85/100",
        "Established domain age of 26 years",
        "Good trust flow (TF 24) indicating quality backlinks"
      ],
      weaknesses: [
        "Moderate citation flow (CF 13) suggests limited backlink diversity",
        "Name may limit appeal to plus-size or niche markets only",
        "Potential for confusion with 'fat' as a negative term",
        "No data on spam but TF/CF ratio should be monitored"
      ],
      useCases: [
        "Plus-size clothing brand or e-commerce store",
        "Fitness apparel targeting body positivity",
        "Health and wellness blog focused on diverse body types",
        "Niche fashion line emphasizing comfort and style"
      ],
      rating: "Good"
    }
  },
  {
    id: 2,
    domain: "techsolutions.net",
    tld: ".net",
    length: 13,
    snagScore: 82,
    trustFlow: 31,
    citationFlow: 28,
    backlinks: {
      domains: 45,
      total: 67
    },
    age: {
      years: 18,
      expiry: "Dec 2024"
    },
    brandability: 78,
    categories: ["Technology", "Business"],
    analysis: {
      summary: "A professional domain perfect for B2B technology services, with strong authority metrics and broad commercial appeal.",
      strengths: [
        "High trust flow indicating quality backlinks",
        "Strong business brandability",
        "Clear technology sector positioning",
        "Good backlink diversity"
      ],
      weaknesses: [
        "Longer domain name may be harder to remember",
        "Generic nature reduces uniqueness",
        ".net extension less preferred than .com"
      ],
      useCases: [
        "IT consulting and services company",
        "Software development agency",
        "Technology blog or news site",
        "B2B SaaS platform"
      ],
      rating: "Excellent"
    }
  }
];

export const mockStats = {
  domainsAnalyzed: "170,000+",
  dailyAnalysis: "50,000+",
  surfaceRate: "< 25%",
  junkFiltered: "100%"
};

export const mockAlerts = [
  {
    id: 1,
    criteria: "SnagScore > 70, .com domains",
    matches: 12,
    lastMatch: "2 hours ago"
  },
  {
    id: 2,
    criteria: "Tech keywords, TF > 20",
    matches: 8,
    lastMatch: "5 hours ago"
  }
];

export const mockUser = {
  id: 1,
  email: "user@example.com",
  subscription: "monthly",
  alerts: 5,
  searches: 150
};