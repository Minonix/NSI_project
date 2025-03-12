import { bootstrapApplication } from '@angular/platform-browser';
import { appConfig } from './app/acceuil/app.config';
import { AppComponent } from './app/acceuil/app.component';

bootstrapApplication(AppComponent, appConfig)
  .catch((err) => console.error(err));
