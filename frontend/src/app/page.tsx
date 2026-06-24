import { Navbar } from "../components/layout/navbar";
import { LandingCTA } from "../components/landing/landing-cta";
import { LandingFeatures } from "../components/landing/landing-features";
import { LandingFooter } from "../components/landing/landing-footer";
import { LandingHero } from "../components/landing/landing-hero";
import { LandingMotion } from "../components/landing/landing-motion";
import { LandingStats } from "../components/landing/landing-stats";

export default function HomePage() {
  return (
    <>
      <Navbar />
      <main className="min-h-screen">
        <div className="mx-auto max-w-7xl px-6 py-10 lg:px-8">
          <LandingMotion>
            <LandingHero />
            <LandingFeatures />
            <LandingCTA />
            <LandingStats />
            <LandingFooter />
          </LandingMotion>
        </div>
      </main>
    </>
  );
}
