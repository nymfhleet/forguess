-- Run this ONCE in your free Supabase project's SQL Editor
-- Creates the global shared FORGUESS leaderboard table with public read & safe insert.

create table if not exists public.scores (
  id text primary key,
  name text not null,
  score double precision not null,
  time double precision not null,
  rounds integer not null default 0,
  solved integer not null default 0,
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
