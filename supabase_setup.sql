-- Run this in your Supabase SQL Editor (safe to re-run anytime!).
-- 1) Global FORGUESS Leaderboard table
create table if not exists public.scores (
  id text primary key,
  name text not null,
  score double precision not null,
  time double precision not null,
  rounds integer not null default 0,
  solved integer not null default 0,
  attempts integer not null default 0,
  best_streak integer not null default 0,
  best_streak_tier text not null default 'COLD IRON',
  date text not null default '',
  day text not null default '',
  mode text not null default 'free',
  difficulty text not null default 'normal',
  settings text not null default '',
  created_at timestamptz not null default now()
);

create index if not exists idx_scores_mode_day_score
  on public.scores (mode, day, score desc, time asc);

alter table public.scores enable row level security;

drop policy if exists "Public can read leaderboard" on public.scores;
create policy "Public can read leaderboard"
  on public.scores for select
  using (true);

drop policy if exists "Public can submit scores" on public.scores;
create policy "Public can submit scores"
  on public.scores for insert
  with check (
    char_length(name) between 1 and 20
    and score >= 0
    and score <= 500000
    and time >= 0
  );

-- 2) Per-User Cloud Profiles table (for Sign Up / Login / Daily Streak sync)
create table if not exists public.profiles (
  user_id uuid primary key references auth.users(id) on delete cascade,
  nickname text not null default 'SMITH',
  data jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);

alter table public.profiles enable row level security;

drop policy if exists "Users can read own profile" on public.profiles;
create policy "Users can read own profile"
  on public.profiles for select
  using (auth.uid() = user_id);

drop policy if exists "Users can insert own profile" on public.profiles;
create policy "Users can insert own profile"
  on public.profiles for insert
  with check (auth.uid() = user_id);

drop policy if exists "Users can update own profile" on public.profiles;
create policy "Users can update own profile"
  on public.profiles for update
  using (auth.uid() = user_id)
  with check (auth.uid() = user_id);

-- Ensure existing tables have the attempts column & proper API role grants
alter table public.scores add column if not exists attempts integer not null default 0;
grant usage on schema public to anon, authenticated;
grant select, insert on table public.scores to anon, authenticated;
grant select, insert, update on table public.profiles to authenticated;

-- 3) Shared Hybrid Gemini Embedding 2 (768D) Vector Cache table
create table if not exists public.word_embeddings (
  phrase text primary key,
  model text not null default 'gemini-embedding-2',
  dims integer not null default 768,
  vec jsonb not null,
  created_at timestamptz not null default now()
);

alter table public.word_embeddings enable row level security;

grant usage on schema public to anon, authenticated;
grant select, insert on table public.word_embeddings to anon, authenticated;

drop policy if exists "Public can read cached embeddings" on public.word_embeddings;
create policy "Public can read cached embeddings"
  on public.word_embeddings for select
  to anon, authenticated
  using (true);

drop policy if exists "Public can insert cached embeddings" on public.word_embeddings;
create policy "Public can insert cached embeddings"
  on public.word_embeddings for insert
  to anon, authenticated
  with check (
    char_length(phrase) between 1 and 80
    and dims = 768
  );
