"""
Views for Note API.
"""
from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import NoteManager
from .serializers import NoteSerializer


def index(request):
    """
    Render the frontend HTML page.
    """
    return render(request, 'index.html')


class NoteViewSet(viewsets.ViewSet):
    """
    ViewSet for Note CRUD operations using in-memory storage.
    """
    
    def list(self, request):
        """
        GET /notes - Retrieve all notes.
        """
        notes = NoteManager.get_all()
        serializer = NoteSerializer(notes, many=True)
        return Response({
            'success': True,
            'data': serializer.data,
            'count': len(serializer.data)
        })

    def retrieve(self, request, pk=None):
        """
        GET /notes/:id - Retrieve a specific note by ID.
        """
        try:
            note_id = int(pk)
        except (ValueError, TypeError):
            return Response(
                {'success': False, 'error': 'Invalid note ID'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        note = NoteManager.get_by_id(note_id)
        if not note:
            return Response(
                {'success': False, 'error': 'Note not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        serializer = NoteSerializer(note)
        return Response({
            'success': True,
            'data': serializer.data
        })

    def create(self, request):
        """
        POST /notes - Create a new note.
        """
        serializer = NoteSerializer(data=request.data)
        if serializer.is_valid():
            note = NoteManager.create(
                title=serializer.validated_data.get('title', ''),
                content=serializer.validated_data.get('content', '')
            )
            return Response(
                {'success': True, 'data': note},
                status=status.HTTP_201_CREATED
            )
        return Response(
            {'success': False, 'error': serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )

    def update(self, request, pk=None):
        """
        PUT /notes/:id - Update a note.
        """
        try:
            note_id = int(pk)
        except (ValueError, TypeError):
            return Response(
                {'success': False, 'error': 'Invalid note ID'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if not NoteManager.exists(note_id):
            return Response(
                {'success': False, 'error': 'Note not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        serializer = NoteSerializer(data=request.data)
        if serializer.is_valid():
            updated_note = NoteManager.update(
                note_id,
                title=serializer.validated_data.get('title'),
                content=serializer.validated_data.get('content')
            )
            return Response({
                'success': True,
                'data': updated_note
            })
        return Response(
            {'success': False, 'error': serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )

    def destroy(self, request, pk=None):
        """
        DELETE /notes/:id - Delete a note.
        """
        try:
            note_id = int(pk)
        except (ValueError, TypeError):
            return Response(
                {'success': False, 'error': 'Invalid note ID'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        deleted = NoteManager.delete(note_id)
        if not deleted:
            return Response(
                {'success': False, 'error': 'Note not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        return Response({
            'success': True,
            'message': 'Note deleted successfully'
        })
