import React from 'react';
import BasicTable from '../ui/table/BasicTable';

const movieData = [
  { id: 1, title: 'The Shawshank Redemption', director: 'Frank Darabont', year: 1994 },
  { id: 2, title: 'The Godfather', director: 'Francis Ford Coppola', year: 1972 },
 
];

const AnalyticsTable = () => {
  const columns = [
    {
      name: 'Title',
      selector: row => row.title,
      sortable: true,
    },
    {
      name: 'Director',
      selector: row => row.director,
      sortable: true,
    },
    {
      name: 'Year',
      selector: row => row.year,
      sortable: true,
    },
  ];

  return (
    <div className='flex flex-col w-full px-5 '>
    <BasicTable
      columns={columns}
      data={movieData}
      title="Movie List"
      pagination
    />
    </div>
  );
};

export default AnalyticsTable;