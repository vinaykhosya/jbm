import React, { useState } from "react";
import MealItemTable from "./MealItemTable";
import { PageHeading } from "../../../components/ui/PageHeading";
import MealItemFilter from "./MealItemFilter";
import SearchInput from "../../../components/ui/SearchInput";
import { Button } from "../../../components/ui/button";

const MealItem = () => {
  const [showFilter, setShowFilter] = useState(false);
  const [searchTerm, setSearchTerm] = useState("");

  const handleAddClick = () => {
    setShowFilter(!showFilter); 
  };

  return (
    <div className="px-5">
      <PageHeading title="Setting >> Meal Item" className=" " />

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

      <MealItemTable searchTerm={searchTerm} />

      {showFilter && <MealItemFilter close={()=>setShowFilter(false)}/>}
    </div>
  );
};

export default MealItem;
