import React from 'react'
import Timeline from '../../components/timeline/Timeline'
import { PageHeading } from '../../components/ui/PageHeading'
import { Button } from "../../components/ui/button";

const MealTimeline = () => {
  return (
    <div>
      <PageHeading title="Meal Timeline"/>
      <div className="pb-8 flex justify-between ">
        <Button className="text-primary bg-lightPrimary px-5">Week</Button>

        <div className='flex gap-5'>
<Button variant="filter">Filter</Button>
          <Button className="bg-primary text-white">Export</Button>
        </div>
      </div>
      <Timeline/>
    </div>
  )
}

export default MealTimeline
