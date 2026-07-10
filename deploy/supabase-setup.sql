-- CISSP quiz app: 学習データ保存テーブル
-- SupabaseダッシュボードのSQL Editorでこのファイル全体を実行してください。

create table if not exists public.quiz_data (
  user_id    uuid primary key references auth.users(id) on delete cascade,
  data       jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);

-- Row Level Security: 自分の行しか読み書きできない
alter table public.quiz_data enable row level security;

drop policy if exists "select own" on public.quiz_data;
create policy "select own" on public.quiz_data
  for select using (auth.uid() = user_id);

drop policy if exists "insert own" on public.quiz_data;
create policy "insert own" on public.quiz_data
  for insert with check (auth.uid() = user_id);

drop policy if exists "update own" on public.quiz_data;
create policy "update own" on public.quiz_data
  for update using (auth.uid() = user_id) with check (auth.uid() = user_id);
