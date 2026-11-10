# -*- coding: utf-8 -*-
"""Teleprompter Studio Core Engine - WPM & Sync Calculations"""
def calculate_teleprompter_metrics(text, target_wpm=130):
    words = [w for w in text.split() if w.strip()]
    word_count = len(words)
    estimated_duration_sec = (word_count / max(50, target_wpm)) * 60.0
    scroll_speed_px_sec = (word_count * 28.0) / max(1.0, estimated_duration_sec)
    
    return {
        "word_count": word_count,
        "char_count": len(text),
        "target_wpm": target_wpm,
        "estimated_duration_sec": round(estimated_duration_sec, 1),
        "estimated_duration_min": round(estimated_duration_sec / 60.0, 2),
        "recommended_scroll_speed_px_sec": round(scroll_speed_px_sec, 2)
    }
