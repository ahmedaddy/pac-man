from __future__ import annotations


from typing import Optional

import pygame


class CheatMode():
    """Manage cheat flags and their interactive overlay."""

    def __init__(self, screen: pygame.Surface) -> None:
        """Initialize cheat flags, panel geometry, and labels.

        Args:
            screen: Pygame surface receiving the rendered content.
        """
        self.screen: pygame.Surface = screen
        self.open: Optional[bool] = None

        self.flags: dict[str, bool] = {
            "invincibility": False,
            "freeze": False,
            "skip": False,
            "increase_speed": False
        }
        self.font: pygame.font.Font = pygame.font.Font(None, 26)

    def hundle_event(self, event: pygame.event.Event) -> bool:

        """Handle cheat-panel input and report whether it consumed the event.

        Args:
            event: Pygame input event to process.

        Returns:
            True if the cheat panel consumed the event; otherwise False.
        """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_c:
                self.open = not self.open
                return True
            if event.key == pygame.K_f:
                self.flags['invincibility'] = not self.flags['invincibility']
            if event.key == pygame.K_g:
                self.flags['freeze'] = not self.flags['freeze']
            if event.key == pygame.K_h:
                self.flags['skip'] = not self.flags['skip']
            if event.key == pygame.K_j:
                self.flags['increase_speed'] = not self.flags['increase_speed']
        if not self.open:
            return False
        return False
