#!/usr/bin/env python3
"""
Generate a constructed language using Claude (Anthropic API).
Produces 50-100 terms, grammar rules, and a usage guide.
The language prioritizes efficiency and English-speaker familiarity.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from anthropic import Anthropic


LANGUAGE_PROMPT = """Design a new constructed language (conlang) with these requirements:

**Core Design Principles:**
- Prioritize EFFICIENCY: short words, minimal redundancy, regular patterns
- Be EASILY UNDERSTOOD by English speakers: use familiar sounds (avoid clicks, rare phonemes), 
  favor Germanic/Latinate roots, intuitive word order (SVO like English)
- Optimize for clarity and brevity in communication

**Required Output Structure (use these exact section headers):**

## 1. VOCABULARY (50-100 terms)
Provide a vocabulary list with this format:
- word | part of speech | English meaning
Include: pronouns (I, you, he/she/it, we, they), common verbs (be, have, do, go, come, see, know, want, think, say), 
numbers 0-10, basic nouns (person, thing, time, way, day, place, world, life, hand, eye, etc.), 
essential modifiers (good, bad, big, small, new, old, many, few), 
question words (what, who, where, when, why, how),
conjunctions (and, or, but, if, because), prepositions (in, on, at, to, from, with).

## 2. GRAMMAR RULES
Provide concise rules covering:
- Word order (e.g., SVO)
- How to form plurals
- Verb conjugation (present/past/future) - keep it simple
- Negation
- Questions
- Possession
- Basic sentence structure patterns
- Any affixes (prefixes/suffixes) and their meanings

## 3. USAGE GUIDE
A brief guide (1-2 pages) showing:
- 5-10 example sentences with translations
- Common phrases (greetings, thanks, yes/no, please/sorry)
- Tips for learners
- Pronunciation notes (use IPA if helpful, or simple approximations)

Keep the language name at the top. Make it practical and learnable."""


def main() -> None:
    load_dotenv()
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("Error: ANTHROPIC_API_KEY not found. Add it to a .env file (see .env.example)")
        exit(1)

    client = Anthropic(api_key=api_key)
    print("Generating constructed language with Claude...")
    print("(This may take 30-60 seconds)\n")

    message = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=8000,
        messages=[{"role": "user", "content": LANGUAGE_PROMPT}],
    )

    text = message.content[0].text
    output_path = Path(__file__).parent / "generated_language.md"
    output_path.write_text(text, encoding="utf-8")
    print(f"Language saved to: {output_path}\n")
    print("=" * 60)
    print(text)


if __name__ == "__main__":
    main()
