import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import MealItem from "./pages/setting/meal-item/MealItem";
import DashboardLayout from "./components/layout/mainComponent/Main";
import Analytics from "./pages/analytics/Analytics";
import SettingMeal from "./pages/setting/meal/SettingMeal";

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<DashboardLayout />}>
          <Route path="/analytics" element={<Analytics />} />
          <Route path="/meal" element={<SettingMeal />} />
          <Route path="/meal-item" element={<MealItem />} />
        </Route>
      </Routes>
    </Router>
  );
}

export default App;
