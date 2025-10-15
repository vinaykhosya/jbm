import React, { useState } from "react";
import { PageHeading } from "../../../components/ui/PageHeading";
import SearchInput from "../../../components/ui/SearchInput";
import { Button } from "../../../components/ui/button";
import MealTable from "../meal/MealTable"
import MealFilter from "./MealFilter";

const SettingMeal = () => {
  const [showFilter, setShowFilter] = useState(false);
  const [searchTerm, setSearchTerm] = useState("");

  const handleAddClick = () => {
    setShowFilter(!showFilter); 
  };

  return (
    <div className="px-5">
      <PageHeading title="Setting >> Meal" className=" " />

      <div className="flex justify-end items-center pb-2">
        <div className="flex gap-4 items-center">
          <SearchInput
            value={searchTerm}
            onChange={(val) => setSearchTerm(val)}
            placeholder="Search Meal"
          />
          <Button className="bg-primary text-white" onClick={handleAddClick}>
            <span className="text-2xl pr-1">+</span> Add
          </Button>
        </div>
      </div>

      <MealTable searchTerm={searchTerm} />

      {showFilter && <MealFilter close={()=>setShowFilter(false)}/>}
    </div>
  );
};

export default SettingMeal;
