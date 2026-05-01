"""
Note Model with in-memory storage.
"""
from django.db import models
from datetime import datetime


class NoteManager:
    """
    In-memory storage manager for notes.
    Uses a class-level dictionary to store notes without database persistence.
    """
    _notes = {}
    _next_id = 1

    @classmethod
    def create(cls, title, content):
        """Create a new note."""
        note_id = cls._next_id
        cls._next_id += 1
        note = {
            'id': note_id,
            'title': title,
            'content': content,
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat()
        }
        cls._notes[note_id] = note
        return note

    @classmethod
    def get_all(cls):
        """Get all notes."""
        return list(cls._notes.values())

    @classmethod
    def get_by_id(cls, note_id):
        """Get a specific note by ID."""
        return cls._notes.get(note_id)

    @classmethod
    def update(cls, note_id, title=None, content=None):
        """Update a note by ID."""
        note = cls._notes.get(note_id)
        if not note:
            return None
        
        if title is not None:
            note['title'] = title
        if content is not None:
            note['content'] = content
        note['updated_at'] = datetime.now().isoformat()
        
        return note

    @classmethod
    def delete(cls, note_id):
        """Delete a note by ID."""
        return cls._notes.pop(note_id, None) is not None

    @classmethod
    def exists(cls, note_id):
        """Check if a note exists."""
        return note_id in cls._notes

    @classmethod
    def clear_all(cls):
        """Clear all notes (useful for testing)."""
        cls._notes.clear()
        cls._next_id = 1
