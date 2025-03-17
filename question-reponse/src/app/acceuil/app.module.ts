import { NgModule } from '@angular/core';
import { BrowserModule } from '@angular/platform-browser';
import { RouterModule } from '@angular/router';
import { AppComponent } from './app.component';
import { routes } from './acceuil/app.routes';
import { WinCreationGameComponent } from './acceuil/win-creation-game/win-creation-game.component';
import { GamePageComponent } from './acceuil/game-page/game-page.component';

@NgModule({
  declarations: [
    AppComponent,
    WinCreationGameComponent,
    GamePageComponent
  ],
  imports: [
    BrowserModule,
    RouterModule.forRoot(routes) // Importez les routes ici
  ],
  providers: [],
  bootstrap: [AppComponent]
})
export class AppModule { }