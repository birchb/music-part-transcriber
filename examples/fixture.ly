\version "2.26.0"
% Newly authored synthetic notation for tool tests, not an excerpt from a work.
\header { title = "Synthetic conversion check" tagline = ##f }
\score {
  \new Staff \fixed c' {
    \key a \major \time 6/8 \transposition ees,
    \tempo "Test" 4. = 96
    \grace { cis16( dis eis } fis4.)\f fis8 cis'!8 b8 |
    \barNumberCheck #2 \mark \markup \box "A"
    \tuplet 4/6 { a16( b cis' d' } \tuplet 2/3 { e'8 fis'8) } |
    \break \barNumberCheck #3
    a2.~ | a4. r4. |
    \repeat unfold 20 { c'8(d' e') f'8(g' a') | }
    \bar "|."
    \barNumberCheck #25
  }
  \layout { }
}
