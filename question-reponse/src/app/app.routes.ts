// filepath: c:\Users\clement martini\Documents\GitHub\NSI_project\question-reponse\src\app\acceuil\app.routes.ts
import { Routes } from '@angular/router';
import { WinCreationGameComponent } from './acceuil/win-creation-game/win-creation-game.component';
import { GamePageComponent } from './game-page/game-page.component';

export const routes: Routes = [
  { path: '', component: WinCreationGameComponent }, // Route pour la page de création de partie
  { path: 'game-page', component: GamePageComponent } // Route pour la page de jeu
];
