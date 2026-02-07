# Automate-AI-v3 (A Full Service Auto)

**The AI-Powered Intelligence Layer for Modern Automotive Shops.**

Automate-AI-v3 is a Next.js application designed to bridge the gap between legacy Shop Management Systems (SMS) and modern AI diagnostics. It utilizes Google Gemini for RAG-based insights, Supabase for data persistence, and the YouTube Data API for automated customer education.

## 📁 Repository Structure

- **`app/`**: Next.js App Router pages and API endpoints.
- **`components/`**: Reusable UI components (e.g., `educational-videos.tsx`).
- **`lib/`**: Utility libraries and service integrations (YouTube, AI logic).
- **`supabase/`**: Database migrations and SQL snippets.
- **`scripts/`**: Python scripts for generating technical documentation.
- **`docs/`**: Project documentation, including architecture, market research, and guides.

## 🚀 Getting Started

### Prerequisites
- Node.js 18+
- Supabase Account
- Google Cloud Project (YouTube Data API enabled)

### Installation

1. **Install Dependencies**
   ```bash
   npm install
   ```

2. **Environment Setup**
   Create a `.env.local` file:
   ```bash
   NEXT_PUBLIC_SUPABASE_URL=your_url
   NEXT_PUBLIC_SUPABASE_ANON_KEY=your_key
   YOUTUBE_API_KEY=your_google_api_key
   GEMINI_API_KEY=your_gemini_key
   ```

3. **Database Migration**
   Run the SQL found in `supabase/migrations/` in your Supabase SQL editor.

4. **Run Development Server**
   ```bash
   npm run dev
   ```

## 🛠️ Key Features
- **AI Diagnostics**: RAG-based repair solutions using Gemini.
- **Video Education**: Auto-curated YouTube videos for customer education.
- **Work Order Management**: Full SQL schema for managing mechanics, vehicles, and orders.
