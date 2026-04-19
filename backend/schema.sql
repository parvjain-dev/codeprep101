-- Extension for UUID generation
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. THE ARCHITECT (User Profile)
CREATE TABLE architects (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    
    -- The Trinity
    current_hp INTEGER DEFAULT 100 CHECK (current_hp <= 100),
    current_energy INTEGER DEFAULT 100 CHECK (current_energy <= 100),
    clarity_score FLOAT DEFAULT 0.0, -- Cumulative mastery (0-100)
    
    -- Progression
    xp INTEGER DEFAULT 0,
    level INTEGER DEFAULT 1,
    consistency_streak INTEGER DEFAULT 0,
    last_active TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 2. THE CODEX (Problems & Patterns)
CREATE TABLE patterns (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL, -- e.g., 'Sliding Window'
    difficulty_tier INTEGER DEFAULT 1 -- 1: Beginner, 2: Intermediate, 3: Expert
);

CREATE TABLE problems (
    id SERIAL PRIMARY KEY,
    pattern_id INTEGER REFERENCES patterns(id),
    title VARCHAR(100) NOT NULL,
    description TEXT NOT NULL,
    optimal_complexity VARCHAR(20), -- e.g., 'O(n)'
    base_code_json JSONB, -- Initial code templates for different languages
    test_cases JSONB NOT NULL -- Input/Output pairs
);

-- 3. THE CHRONICLE (Activity Logs)
-- This tracks every submission and its impact on the Trinity
CREATE TABLE attempt_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    architect_id UUID REFERENCES architects(id),
    problem_id INTEGER REFERENCES problems(id),
    submitted_code TEXT,
    execution_time_ms FLOAT,
    memory_usage_mb FLOAT,
    complexity_detected VARCHAR(20), -- Captured by the Executioner
    hp_impact INTEGER, -- How much HP was lost/gained
    energy_impact INTEGER, -- How much Energy was spent
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 4. THE MEDITATION (Reflections)
CREATE TABLE reflections (
    id SERIAL PRIMARY KEY,
    attempt_id UUID REFERENCES attempt_logs(id),
    architect_id UUID REFERENCES architects(id),
    user_input TEXT, -- The "Why" answer
    clarity_earned FLOAT, -- Scored by the AI Sensei
    hp_recovered INTEGER
);