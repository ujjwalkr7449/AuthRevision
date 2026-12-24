
import { Link, useNavigate } from "react-router-dom";
import { useState } from "react";
import { Button } from "@/components/ui/button";
import {
  ArrowRight,
  ShieldCheck,
  Zap,
  Users,
} from "lucide-react";
import { clearSession } from "@/lib/api";

export default function Landing() {
  const navigate = useNavigate();
  const [user] = useState(() => {
    try { return JSON.parse(localStorage.getItem("auth_user")); } catch { return null; }
  });
  const logout = () => { clearSession(); navigate("/"); window.location.reload(); };
  return (
    <div className="min-h-screen bg-slate-950 text-white">

      {/* Navbar */}
      <nav className="flex items-center justify-between px-8 py-5 border-b border-slate-800">

        <h1 className="text-2xl font-bold text-blue-400">
          AuthApp
        </h1>

        <div className="flex gap-3">
          {user ? <>
            <span className="self-center text-sm text-slate-300">Hi, {user.name}</span>
            <Button onClick={logout} className="bg-slate-800 hover:bg-slate-700">Log out</Button>
          </> : <><Link to="/login">
            <Button className="bg-blue-600 hover:bg-blue-700">
              Login
            </Button>
          </Link><Link to="/signup">
            <Button className="bg-blue-600 hover:bg-blue-700">
              Sign Up
            </Button>
          </Link></>}
        </div>
      </nav>

      {/* Hero Section */}
      <section className="min-h-[75vh] flex flex-col items-center justify-center text-center px-6">

        <div className="mb-6 rounded-full bg-blue-500/10 px-5 py-2 text-blue-400">
          Welcome to AuthApp
        </div>

        <h2 className="text-4xl md:text-6xl font-bold max-w-3xl leading-tight">
          Your Secure Journey
          <span className="text-blue-400"> Starts Here</span>
        </h2>

        <p className="mt-6 max-w-xl text-slate-400 text-lg">
          Create your account, securely log in, and
          experience a simple and reliable platform.
        </p>

        {!user && <div className="flex flex-wrap justify-center gap-4 mt-8">

          <Link to="/signup">
            <Button size="lg" className="bg-blue-600 hover:bg-blue-700">
              Get Started
              <ArrowRight className="ml-2 h-5 w-5" />
            </Button>
          </Link>

          <Link to="/login">
            <Button size="lg" className="bg-slate-800 hover:bg-slate-700">
              Login to Account
            </Button>
          </Link>

        </div>}
      </section>

      {/* Features */}
      <section className="grid grid-cols-1 md:grid-cols-3 gap-6 px-8 pb-16 max-w-6xl mx-auto">

        <div className="bg-slate-900 p-6 rounded-xl border border-slate-800">
          <ShieldCheck className="h-9 w-9 text-blue-400 mb-4" />
          <h3 className="text-xl font-semibold">Secure Access</h3>
          <p className="text-slate-400 mt-2">
            Authentication designed to protect your account.
          </p>
        </div>

        <div className="bg-slate-900 p-6 rounded-xl border border-slate-800">
          <Zap className="h-9 w-9 text-blue-400 mb-4" />
          <h3 className="text-xl font-semibold">Simple Experience</h3>
          <p className="text-slate-400 mt-2">
            Easy signup and login experience.
          </p>
        </div>

        <div className="bg-slate-900 p-6 rounded-xl border border-slate-800">
          <Users className="h-9 w-9 text-blue-400 mb-4" />
          <h3 className="text-xl font-semibold">User Friendly</h3>
          <p className="text-slate-400 mt-2">
            A clean and simple interface for everyone.
          </p>
        </div>

      </section>

      <footer className="text-center text-slate-500 py-6 border-t border-slate-800">
        © 2026 AuthApp. All rights reserved.
      </footer>

    </div>
  );
}
