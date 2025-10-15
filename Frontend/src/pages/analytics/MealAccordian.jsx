import React from "react";
import {
  Accordion,
  AccordionItem,
  AccordionTrigger,
  AccordionContent,
} from "../../components/ui/Accordian";

const MealAccordion = () => {
  const meals = [
    {
      title: "Morning Meal 1",
      time: "01:00 PM - 03:00 PM",
      items: [
        { name: "Meal Item 1", outOfStock: true },
        { name: "Meal Item 2" },
        { name: "Meal Item 3" },
        { name: "Meal Item 4" },
      ],
    },
    {
      title: "Morning Meal 2",
      time: "01:00 PM - 03:00 PM",
      items: [
        { name: "Meal Item 1", outOfStock: true },
        { name: "Meal Item 2" },
        { name: "Meal Item 3" },
        { name: "Meal Item 4" },
      ],
    },
    {
      title: "Morning Meal 3",
      time: "01:00 PM - 03:00 PM",
      items: [
        { name: "Meal Item 1", outOfStock: true },
        { name: "Meal Item 2" },
        { name: "Meal Item 3" },
        { name: "Meal Item 4" },
      ],
    },
    {
      title: "Afternoon Meal 1",
      time: "01:00 PM - 03:00 PM",
      items: [
        { name: "Meal Item 1", outOfStock: true },
        { name: "Meal Item 2" },
        { name: "Meal Item 3" },
        { name: "Meal Item 4" },
      ],
    },
    {
      title: "Afternoon Meal 2",
      time: "01:00 PM - 03:00 PM",
      items: [
        { name: "Meal Item 1", outOfStock: true },
        { name: "Meal Item 2" },
        { name: "Meal Item 3" },
        { name: "Meal Item 4" },
      ],
    },
     {
      title: "Afternoon Meal 3",
      time: "01:00 PM - 03:00 PM",
      items: [
        { name: "Meal Item 1", outOfStock: true },
        { name: "Meal Item 2" },
        { name: "Meal Item 3" },
        { name: "Meal Item 4" },
      ],
    },
  ];

  return (
    <div className="space-y-3">
      <h2 className="text-md font-medium text-darkGray">Menu</h2>

      <Accordion type="multiple" className="space-y-6 no-underline">
        {meals.map((meal, index) => (
          <AccordionItem
            key={index}
            value={`item-${index}`}
            className="bg-lightPrimary rounded-md border-2 border-lightGray no-underline"
          >
            <AccordionTrigger className="px-4 py-2 no-underline text-[16px] font-medium flex flex-row  w-full  hover:bg-gray-200 rounded-md">
              <div className="text-primary font-medium">{meal.title}</div>
              <br />
              <div className="text-sm ">{meal.time}</div>
            </AccordionTrigger>

            <AccordionContent className="px-4 py-3 space-y-1 text-darkgray">
              {meal.items && meal.items.length > 0 ? (
                meal.items.map((item, idx) => (
                  <div key={idx} className="flex items-center justify-between">
                    <div className="flex items-center gap-2">
                      {/* <span>🍽️</span> */}
                      <span>{item.name}</span>
                    </div>
                    {item.outOfStock && (
                      <span className="bg-red-100 text-red-500 text-xs px-2 py-1 rounded-md">
                        Out of Stock
                      </span>
                    )}
                  </div>
                ))
              ) : (
                <p className="text-gray-400 ">No items available</p>
              )}
            </AccordionContent>
          </AccordionItem>
        ))}
      </Accordion>
    </div>
  );
};

export default MealAccordion;
