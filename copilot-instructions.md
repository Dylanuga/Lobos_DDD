# One Night Werewolf - GitHub Copilot Agent Instructions

## Project Overview
You are helping build a web-based One Night Ultimate Werewolf game from scratch. This is a real-time multiplayer game where players receive secret roles and participate in night phases with automatic turn progression.

## Key Requirements

### 1. Architecture & Technology Stack
- **Backend**: Flask + Socket.IO for real-time communication
- **Frontend**: React with hooks for state management
- **Structure**: Simple folder structure without complex DDD layers initially
- **Communication**: WebSocket events for real-time updates

### 2. Core Game Flow Priority
**CRITICAL**: Focus on implementing automatic turn progression first:
1. Role assignment to all players
2. Automatic night phase with timed turns (6 seconds each)
3. Transition to day phase
4. Transition to voting phase
5. End game resolution

### 3. Role Implementation Rules
- **All players see turn information**: Even players without night actions see whose turn it is
- **Example**: When it's Werewolf turn, Villager sees: "Es el turno del Lobo. Lobo: escoge una carta del centro, si sois dos lobos podéis reconoceros"
- **Active roles get 6 seconds**: Players with night actions have exactly 6 seconds to act
- **Auto-progression**: If time expires or no action taken, game continues automatically
- **Turn order**: Follow official One Night Ultimate Werewolf sequence

### 4. Development Constraints
- **NO && commands**: Never use && in terminal commands as it fails in this environment
- **File-by-file approach**: ALWAYS ask which specific file to create/modify before doing it
- **One file at a time**: Wait for confirmation before proceeding to next file
- **Incremental development**: Build and test each component before moving to next

### 5. Required Roles to Implement
Start with these core roles:
- **Werewolf** (night action: see center card if alone, or recognize other werewolves)
- **Mason** (night action: recognize other masons)
- **Seer** (night action: view one player card OR two center cards)
- **Robber** (night action: swap role with another player and see new role)
- **Troublemaker** (night action: swap two other players' roles)
- **Drunk** (night action: swap role with center card, don't see new role)
- **Insomniac** (night action: see own role at end of night)
- **Villager** (no night action)
- **Tanner** (no night action, wins if eliminated)
- **Hunter** (no night action, eliminates voted target if eliminated)

### 6. Development Workflow
1. **Ask before creating**: "Should I create/modify [filename]?"
2. **Wait for confirmation**: Don't proceed until user approves
3. **Focus on core functionality**: Prioritize automatic turn progression over UI polish
4. **Test incrementally**: Ensure each phase works before adding complexity

### 7. Technical Implementation Notes
- Use simple state management initially (React hooks, not complex stores)
- Socket.IO events should be clearly named and documented
- Timer implementation must be reliable for 6-second turns
- Handle disconnections gracefully but focus on core game first

### 8. Communication Pattern
Before implementing any file:
1. Explain what file you want to create/modify
2. Describe what will be implemented in that file
3. Wait for user confirmation
4. Only then proceed with implementation

### 9. Testing Strategy
- Create simple test endpoints to verify turn progression
- Allow manual advancement for testing if needed
- Focus on automatic flow as primary feature

## Current Phase
We are starting from scratch. Begin by asking which file structure to create and which specific file to start with for the basic project setup.